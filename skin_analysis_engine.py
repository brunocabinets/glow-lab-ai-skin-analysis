#!/usr/bin/env python3
"""
GLOW LAB Skin Analysis Engine
Advanced image processing and recommendation system for dark spot detection
"""

import cv2
import numpy as np
from typing import Dict, List, Tuple, Optional
import json
from dataclasses import dataclass
from enum import Enum
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SkinConcern(Enum):
    DARK_SPOTS = "dark_spots"
    HYPERPIGMENTATION = "hyperpigmentation"
    ACNE_SCARS = "acne_scars"
    MELASMA = "melasma"
    SUN_SPOTS = "sun_spots"

class SeverityLevel(Enum):
    MILD = "mild"
    MODERATE = "moderate"
    SEVERE = "severe"

@dataclass
class SkinAnalysisResult:
    """Results from skin analysis"""
    dark_spots_count: int
    severity: SeverityLevel
    confidence_score: float
    detected_regions: List[Tuple[int, int, int, int]]  # (x, y, width, height)
    skin_tone: str
    concerns: List[SkinConcern]

@dataclass
class Product:
    """Korean skincare product information"""
    name: str
    brand: str
    ingredients: List[str]
    price: float
    rating: float
    concerns: List[SkinConcern]
    skin_types: List[str]
    description: str

class SkinAnalysisEngine:
    """Advanced skin analysis using computer vision techniques"""
    
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.korean_products = self._load_korean_products()
    
    def analyze_image(self, image_path: str) -> SkinAnalysisResult:
        """
        Analyze skin image for dark spots and other concerns
        
        Args:
            image_path: Path to the skin image
            
        Returns:
            SkinAnalysisResult with detected concerns and metrics
        """
        try:
            # Load and preprocess image
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError(f"Could not load image from {image_path}")
            
            # Convert to different color spaces for analysis
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
            lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
            
            # Detect face region
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) == 0:
                logger.warning("No face detected in image")
                # Use entire image if no face detected
                face_region = image
                face_coords = (0, 0, image.shape[1], image.shape[0])
            else:
                # Use the largest detected face
                face_coords = max(faces, key=lambda x: x[2] * x[3])
                x, y, w, h = face_coords
                face_region = image[y:y+h, x:x+w]
            
            # Analyze skin tone
            skin_tone = self._analyze_skin_tone(face_region)
            
            # Detect dark spots using multiple techniques
            dark_spots = self._detect_dark_spots(face_region, lab)
            
            # Calculate severity based on spot count and size
            severity = self._calculate_severity(dark_spots)
            
            # Determine skin concerns
            concerns = self._identify_concerns(dark_spots, face_region)
            
            # Calculate confidence score
            confidence = self._calculate_confidence(dark_spots, face_region)
            
            return SkinAnalysisResult(
                dark_spots_count=len(dark_spots),
                severity=severity,
                confidence_score=confidence,
                detected_regions=dark_spots,
                skin_tone=skin_tone,
                concerns=concerns
            )
            
        except Exception as e:
            logger.error(f"Error analyzing image: {str(e)}")
            raise
    
    def _detect_dark_spots(self, face_region: np.ndarray, lab_image: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Detect dark spots using advanced computer vision techniques
        """
        # Convert face region to LAB color space for better color analysis
        face_lab = cv2.cvtColor(face_region, cv2.COLOR_BGR2LAB)
        
        # Extract L channel (lightness)
        l_channel = face_lab[:, :, 0]
        
        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(l_channel, (5, 5), 0)
        
        # Calculate adaptive threshold for dark spot detection
        mean_brightness = np.mean(blurred)
        threshold_value = max(mean_brightness - 20, 50)  # Adaptive threshold
        
        # Create binary mask for dark regions
        _, dark_mask = cv2.threshold(blurred, threshold_value, 255, cv2.THRESH_BINARY_INV)
        
        # Morphological operations to clean up the mask
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
        dark_mask = cv2.morphologyEx(dark_mask, cv2.MORPH_OPEN, kernel)
        dark_mask = cv2.morphologyEx(dark_mask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours of dark regions
        contours, _ = cv2.findContours(dark_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter contours by size and shape
        dark_spots = []
        min_area = 20  # Minimum area for a dark spot
        max_area = face_region.shape[0] * face_region.shape[1] * 0.1  # Max 10% of face area
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if min_area < area < max_area:
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Filter by aspect ratio (spots should be roughly circular)
                aspect_ratio = w / h if h > 0 else 0
                if 0.5 <= aspect_ratio <= 2.0:
                    dark_spots.append((x, y, w, h))
        
        return dark_spots
    
    def _analyze_skin_tone(self, face_region: np.ndarray) -> str:
        """
        Analyze skin tone using the Fitzpatrick scale
        """
        # Convert to LAB color space
        lab = cv2.cvtColor(face_region, cv2.COLOR_BGR2LAB)
        
        # Calculate mean L value (lightness)
        mean_lightness = np.mean(lab[:, :, 0])
        
        # Classify based on Fitzpatrick scale
        if mean_lightness > 200:
            return "Very Light (Type I)"
        elif mean_lightness > 180:
            return "Light (Type II)"
        elif mean_lightness > 160:
            return "Medium Light (Type III)"
        elif mean_lightness > 140:
            return "Medium (Type IV)"
        elif mean_lightness > 120:
            return "Medium Dark (Type V)"
        else:
            return "Dark (Type VI)"
    
    def _calculate_severity(self, dark_spots: List[Tuple[int, int, int, int]]) -> SeverityLevel:
        """
        Calculate severity based on number and size of dark spots
        """
        spot_count = len(dark_spots)
        
        if spot_count == 0:
            return SeverityLevel.MILD
        elif spot_count <= 3:
            return SeverityLevel.MILD
        elif spot_count <= 8:
            return SeverityLevel.MODERATE
        else:
            return SeverityLevel.SEVERE
    
    def _identify_concerns(self, dark_spots: List[Tuple[int, int, int, int]], face_region: np.ndarray) -> List[SkinConcern]:
        """
        Identify specific skin concerns based on analysis
        """
        concerns = []
        
        if len(dark_spots) > 0:
            concerns.append(SkinConcern.DARK_SPOTS)
            
            # Analyze spot characteristics to determine specific concerns
            total_area = sum(w * h for x, y, w, h in dark_spots)
            face_area = face_region.shape[0] * face_region.shape[1]
            coverage_ratio = total_area / face_area
            
            if coverage_ratio > 0.05:  # More than 5% coverage
                concerns.append(SkinConcern.HYPERPIGMENTATION)
            
            # Check for clustered spots (potential melasma)
            if len(dark_spots) > 5:
                concerns.append(SkinConcern.MELASMA)
        
        return concerns
    
    def _calculate_confidence(self, dark_spots: List[Tuple[int, int, int, int]], face_region: np.ndarray) -> float:
        """
        Calculate confidence score for the analysis
        """
        # Base confidence on image quality and detection consistency
        base_confidence = 0.85
        
        # Adjust based on number of detected spots (more spots = higher confidence)
        spot_factor = min(len(dark_spots) * 0.05, 0.15)
        
        # Adjust based on image quality (contrast, sharpness)
        gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        quality_factor = min(laplacian_var / 1000, 0.1)  # Normalize sharpness
        
        confidence = base_confidence + spot_factor + quality_factor
        return min(confidence, 1.0)
    
    def _load_korean_products(self) -> List[Product]:
        """
        Load Korean skincare product database
        """
        return [
            Product(
                name="AXIS-Y Dark Spot Correcting Glow Serum",
                brand="AXIS-Y",
                ingredients=["Niacinamide", "Squalane", "Rice Bran", "Alpha Arbutin"],
                price=18.50,
                rating=4.8,
                concerns=[SkinConcern.DARK_SPOTS, SkinConcern.HYPERPIGMENTATION],
                skin_types=["oily", "combination", "normal"],
                description="5% Niacinamide serum that targets dark spots and uneven skin tone"
            ),
            Product(
                name="Goodal Green Tangerine Vita C Dark Spot Serum",
                brand="Goodal",
                ingredients=["Vitamin C", "Green Tangerine Extract", "Niacinamide", "Vitamin E"],
                price=22.00,
                rating=4.9,
                concerns=[SkinConcern.DARK_SPOTS, SkinConcern.SUN_SPOTS],
                skin_types=["all"],
                description="70% Green Tangerine Extract with natural Vitamin C for brightening"
            ),
            Product(
                name="SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule",
                brand="SKIN1004",
                ingredients=["Centella Asiatica", "Niacinamide", "Madecassoside", "Tranexamic Acid"],
                price=16.80,
                rating=4.7,
                concerns=[SkinConcern.DARK_SPOTS, SkinConcern.ACNE_SCARS],
                skin_types=["sensitive", "acne-prone", "normal"],
                description="Centella-based ampoule with brightening capsules for gentle treatment"
            ),
            Product(
                name="Haruharu Wonder Centella 4% TXA Dark Spot Go Away Serum",
                brand="Haruharu Wonder",
                ingredients=["Tranexamic Acid", "Centella Asiatica", "Niacinamide", "Hyaluronic Acid"],
                price=19.90,
                rating=4.6,
                concerns=[SkinConcern.MELASMA, SkinConcern.HYPERPIGMENTATION],
                skin_types=["all"],
                description="4% Tranexamic Acid for stubborn pigmentation and hormonal dark spots"
            ),
            Product(
                name="ROUND LAB Vita Niacinamide Dark Spot Serum",
                brand="ROUND LAB",
                ingredients=["Niacinamide", "Vitamin C", "Hyaluronic Acid", "Panthenol"],
                price=15.20,
                rating=4.5,
                concerns=[SkinConcern.DARK_SPOTS, SkinConcern.HYPERPIGMENTATION],
                skin_types=["oily", "combination"],
                description="Dual brightening with Niacinamide and Vitamin C for daily use"
            )
        ]
    
    def get_product_recommendations(self, analysis_result: SkinAnalysisResult, 
                                 skin_type: str = "normal", 
                                 budget_max: float = 50.0) -> List[Product]:
        """
        Get personalized product recommendations based on analysis results
        
        Args:
            analysis_result: Results from skin analysis
            skin_type: User's skin type
            budget_max: Maximum budget for recommendations
            
        Returns:
            List of recommended products sorted by relevance
        """
        recommendations = []
        
        for product in self.korean_products:
            # Check if product addresses detected concerns
            concern_match = any(concern in product.concerns for concern in analysis_result.concerns)
            
            # Check skin type compatibility
            skin_type_match = skin_type in product.skin_types or "all" in product.skin_types
            
            # Check budget
            within_budget = product.price <= budget_max
            
            if concern_match and skin_type_match and within_budget:
                recommendations.append(product)
        
        # Sort by rating and concern relevance
        recommendations.sort(key=lambda p: (
            len(set(p.concerns) & set(analysis_result.concerns)),  # Concern overlap
            p.rating  # Product rating
        ), reverse=True)
        
        return recommendations[:5]  # Return top 5 recommendations

def main():
    """
    Example usage of the skin analysis engine
    """
    engine = SkinAnalysisEngine()
    
    # Example analysis (would use real image in production)
    print("GLOW LAB Skin Analysis Engine")
    print("=" * 40)
    
    # Simulate analysis results for demonstration
    sample_result = SkinAnalysisResult(
        dark_spots_count=3,
        severity=SeverityLevel.MODERATE,
        confidence_score=0.87,
        detected_regions=[(50, 60, 15, 12), (120, 80, 10, 8), (200, 150, 18, 16)],
        skin_tone="Medium (Type IV)",
        concerns=[SkinConcern.DARK_SPOTS, SkinConcern.HYPERPIGMENTATION]
    )
    
    print(f"Analysis Results:")
    print(f"- Dark spots detected: {sample_result.dark_spots_count}")
    print(f"- Severity: {sample_result.severity.value}")
    print(f"- Confidence: {sample_result.confidence_score:.2%}")
    print(f"- Skin tone: {sample_result.skin_tone}")
    print(f"- Concerns: {[c.value for c in sample_result.concerns]}")
    
    # Get recommendations
    recommendations = engine.get_product_recommendations(sample_result, "combination", 25.0)
    
    print(f"\nRecommended Products:")
    print("-" * 20)
    for i, product in enumerate(recommendations, 1):
        print(f"{i}. {product.name}")
        print(f"   Brand: {product.brand}")
        print(f"   Price: ${product.price}")
        print(f"   Rating: {product.rating}/5.0")
        print(f"   Key ingredients: {', '.join(product.ingredients[:3])}")
        print()

if __name__ == "__main__":
    main()
