#!/usr/bin/env python3
"""
GLOW LAB Backend Server
FastAPI server for handling skin analysis and product recommendations
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os
import tempfile
import logging
from datetime import datetime
import json

from skin_analysis_engine import SkinAnalysisEngine, SkinAnalysisResult, Product, SkinConcern, SeverityLevel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="GLOW LAB API",
    description="Korean Skincare AI Analysis API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize skin analysis engine
analysis_engine = SkinAnalysisEngine()

# Pydantic models for API requests/responses
class UserProfile(BaseModel):
    name: str
    age_range: str
    skin_type: str
    primary_concerns: List[str]
    sensitivity_level: str

class AnalysisRequest(BaseModel):
    user_id: str
    skin_type: Optional[str] = "normal"
    budget_max: Optional[float] = 50.0

class AnalysisResponse(BaseModel):
    analysis_id: str
    timestamp: str
    dark_spots_count: int
    severity: str
    confidence_score: float
    skin_tone: str
    concerns: List[str]
    detected_regions: List[dict]

class ProductResponse(BaseModel):
    name: str
    brand: str
    ingredients: List[str]
    price: float
    rating: float
    concerns: List[str]
    skin_types: List[str]
    description: str

class RecommendationResponse(BaseModel):
    analysis_id: str
    recommendations: List[ProductResponse]
    total_count: int

class ProgressEntry(BaseModel):
    date: str
    dark_spots_count: int
    severity: str
    improvement_percentage: float

class ProgressResponse(BaseModel):
    user_id: str
    entries: List[ProgressEntry]
    overall_improvement: float
    trend: str

# In-memory storage (in production, use a proper database)
user_profiles = {}
analysis_history = {}
progress_data = {}

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "GLOW LAB API is running", "version": "1.0.0"}

@app.post("/api/users/profile", response_model=dict)
async def create_user_profile(profile: UserProfile):
    """Create or update user profile"""
    try:
        user_id = f"user_{len(user_profiles) + 1}"
        user_profiles[user_id] = profile.dict()
        user_profiles[user_id]["created_at"] = datetime.now().isoformat()
        
        logger.info(f"Created profile for user {user_id}")
        return {"user_id": user_id, "status": "success"}
    
    except Exception as e:
        logger.error(f"Error creating user profile: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create user profile")

@app.get("/api/users/{user_id}/profile", response_model=UserProfile)
async def get_user_profile(user_id: str):
    """Get user profile"""
    if user_id not in user_profiles:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile_data = user_profiles[user_id].copy()
    profile_data.pop("created_at", None)
    return UserProfile(**profile_data)

@app.post("/api/analysis/upload", response_model=AnalysisResponse)
async def analyze_skin_image(
    file: UploadFile = File(...),
    user_id: str = "default",
    skin_type: str = "normal"
):
    """
    Upload and analyze skin image for dark spots
    """
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        try:
            # Analyze the image
            result = analysis_engine.analyze_image(temp_file_path)
            
            # Generate analysis ID
            analysis_id = f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{user_id}"
            
            # Store analysis result
            analysis_data = {
                "result": result,
                "user_id": user_id,
                "timestamp": datetime.now().isoformat(),
                "file_name": file.filename
            }
            analysis_history[analysis_id] = analysis_data
            
            # Update progress tracking
            if user_id not in progress_data:
                progress_data[user_id] = []
            
            progress_data[user_id].append({
                "date": datetime.now().strftime('%Y-%m-%d'),
                "dark_spots_count": result.dark_spots_count,
                "severity": result.severity.value,
                "analysis_id": analysis_id
            })
            
            # Convert detected regions to dict format
            regions = [
                {"x": x, "y": y, "width": w, "height": h}
                for x, y, w, h in result.detected_regions
            ]
            
            response = AnalysisResponse(
                analysis_id=analysis_id,
                timestamp=analysis_data["timestamp"],
                dark_spots_count=result.dark_spots_count,
                severity=result.severity.value,
                confidence_score=result.confidence_score,
                skin_tone=result.skin_tone,
                concerns=[concern.value for concern in result.concerns],
                detected_regions=regions
            )
            
            logger.info(f"Analysis completed for user {user_id}: {result.dark_spots_count} spots detected")
            return response
            
        finally:
            # Clean up temporary file
            os.unlink(temp_file_path)
    
    except Exception as e:
        logger.error(f"Error analyzing image: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/api/analysis/{analysis_id}/recommendations", response_model=RecommendationResponse)
async def get_product_recommendations(
    analysis_id: str,
    budget_max: float = 50.0
):
    """
    Get product recommendations based on analysis results
    """
    if analysis_id not in analysis_history:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    try:
        analysis_data = analysis_history[analysis_id]
        result = analysis_data["result"]
        user_id = analysis_data["user_id"]
        
        # Get user skin type if available
        skin_type = "normal"
        if user_id in user_profiles:
            skin_type = user_profiles[user_id].get("skin_type", "normal")
        
        # Get recommendations
        recommendations = analysis_engine.get_product_recommendations(
            result, skin_type, budget_max
        )
        
        # Convert to response format
        product_responses = [
            ProductResponse(
                name=product.name,
                brand=product.brand,
                ingredients=product.ingredients,
                price=product.price,
                rating=product.rating,
                concerns=[concern.value for concern in product.concerns],
                skin_types=product.skin_types,
                description=product.description
            )
            for product in recommendations
        ]
        
        response = RecommendationResponse(
            analysis_id=analysis_id,
            recommendations=product_responses,
            total_count=len(product_responses)
        )
        
        logger.info(f"Generated {len(recommendations)} recommendations for analysis {analysis_id}")
        return response
    
    except Exception as e:
        logger.error(f"Error generating recommendations: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to generate recommendations")

@app.get("/api/users/{user_id}/progress", response_model=ProgressResponse)
async def get_user_progress(user_id: str):
    """
    Get user's progress tracking data
    """
    if user_id not in progress_data:
        # Return empty progress for new users
        return ProgressResponse(
            user_id=user_id,
            entries=[],
            overall_improvement=0.0,
            trend="no_data"
        )
    
    try:
        entries = progress_data[user_id]
        
        # Calculate improvement percentage
        if len(entries) < 2:
            improvement = 0.0
            trend = "insufficient_data"
        else:
            first_count = entries[0]["dark_spots_count"]
            latest_count = entries[-1]["dark_spots_count"]
            
            if first_count == 0:
                improvement = 0.0
            else:
                improvement = ((first_count - latest_count) / first_count) * 100
            
            # Determine trend
            if improvement > 10:
                trend = "improving"
            elif improvement < -10:
                trend = "worsening"
            else:
                trend = "stable"
        
        # Create progress entries with improvement calculations
        progress_entries = []
        for i, entry in enumerate(entries):
            if i == 0:
                entry_improvement = 0.0
            else:
                first_count = entries[0]["dark_spots_count"]
                current_count = entry["dark_spots_count"]
                if first_count == 0:
                    entry_improvement = 0.0
                else:
                    entry_improvement = ((first_count - current_count) / first_count) * 100
            
            progress_entries.append(ProgressEntry(
                date=entry["date"],
                dark_spots_count=entry["dark_spots_count"],
                severity=entry["severity"],
                improvement_percentage=entry_improvement
            ))
        
        response = ProgressResponse(
            user_id=user_id,
            entries=progress_entries,
            overall_improvement=improvement,
            trend=trend
        )
        
        logger.info(f"Retrieved progress data for user {user_id}: {len(entries)} entries")
        return response
    
    except Exception as e:
        logger.error(f"Error retrieving progress data: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to retrieve progress data")

@app.get("/api/analysis/{analysis_id}", response_model=AnalysisResponse)
async def get_analysis_result(analysis_id: str):
    """
    Get specific analysis result
    """
    if analysis_id not in analysis_history:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    analysis_data = analysis_history[analysis_id]
    result = analysis_data["result"]
    
    # Convert detected regions to dict format
    regions = [
        {"x": x, "y": y, "width": w, "height": h}
        for x, y, w, h in result.detected_regions
    ]
    
    return AnalysisResponse(
        analysis_id=analysis_id,
        timestamp=analysis_data["timestamp"],
        dark_spots_count=result.dark_spots_count,
        severity=result.severity.value,
        confidence_score=result.confidence_score,
        skin_tone=result.skin_tone,
        concerns=[concern.value for concern in result.concerns],
        detected_regions=regions
    )

@app.get("/api/products", response_model=List[ProductResponse])
async def get_all_products():
    """
    Get all available Korean skincare products
    """
    try:
        products = analysis_engine.korean_products
        
        product_responses = [
            ProductResponse(
                name=product.name,
                brand=product.brand,
                ingredients=product.ingredients,
                price=product.price,
                rating=product.rating,
                concerns=[concern.value for concern in product.concerns],
                skin_types=product.skin_types,
                description=product.description
            )
            for product in products
        ]
        
        return product_responses
    
    except Exception as e:
        logger.error(f"Error retrieving products: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to retrieve products")

@app.get("/api/stats")
async def get_api_stats():
    """
    Get API usage statistics
    """
    return {
        "total_users": len(user_profiles),
        "total_analyses": len(analysis_history),
        "total_products": len(analysis_engine.korean_products),
        "api_version": "1.0.0"
    }

if __name__ == "__main__":
    # Run the server
    uvicorn.run(
        "backend_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
