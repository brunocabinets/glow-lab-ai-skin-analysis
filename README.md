# 🌟 GLOW LAB - AI Skin Analysis Mobile App

[![React](https://img.shields.io/badge/React-18.0+-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

> **AI-powered skin analysis mobile app for GLOW LAB Korean skincare spa. Features dark spot detection, personalized K-beauty product recommendations, and progress tracking using iPhone camera technology.**

## 🎯 Features

- 🔬 **AI-Powered Skin Analysis** - Advanced computer vision for dark spot detection
- 🛍️ **K-Beauty Recommendations** - Curated Korean skincare products
- 📊 **Progress Tracking** - Visual improvement monitoring over time
- 📱 **Mobile-First Design** - Optimized for iPhone camera capabilities
- 🔒 **Privacy-First** - On-device image processing
- 🎨 **Beautiful UI** - Korean beauty-inspired interface

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- Python 3.9+
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/brunocabinets/glow-lab-ai-skin-analysis.git
   cd glow-lab-ai-skin-analysis
   ```

2. **Install frontend dependencies**
   ```bash
   npm install
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the development servers**
   
   Frontend (React):
   ```bash
   npm run dev
   ```
   
   Backend (FastAPI):
   ```bash
   python backend_server.py
   ```

5. **Open your browser**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 📱 Run on iPhone (Xcode)

The `ios/` folder is a ready-to-open Xcode project (built with [Capacitor](https://capacitorjs.com/)) that wraps the web app as a native iPhone app. The web app is already bundled inside it, so a Mac needs only Xcode 26 or newer.

1. Open `ios/App/App.xcodeproj` in Xcode.
2. Wait for "Resolving Package Dependencies" to finish (first time only; it needs internet).
3. Pick an iPhone simulator in the toolbar at the top and press ▶ (Run).

To run on a real iPhone, select the **App** target → **Signing & Capabilities**, choose your Apple ID under **Team**, plug in the phone and press ▶.

After changing the web code, refresh the copy inside the Xcode project:

```bash
npm run ios:sync
```

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React App     │    │   FastAPI       │    │   OpenCV        │
│   (Frontend)    │◄──►│   (Backend)     │◄──►│   (Analysis)    │
│                 │    │                 │    │                 │
│ • UI Components │    │ • REST APIs     │    │ • Image Proc.   │
│ • State Mgmt    │    │ • Data Models   │    │ • ML Models     │
│ • Routing       │    │ • Auth & Valid. │    │ • Algorithms    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📱 iPhone Camera Integration

The app maximizes iPhone camera capabilities:

- **Hardware Support**: iPhone 11+ with 12MP-48MP cameras
- **Vision Framework**: Apple's native computer vision APIs
- **TrueDepth Camera**: Enhanced facial analysis capabilities
- **On-Device Processing**: Privacy-preserving local analysis
- **Real-Time Feedback**: Live preview and guidance

## 🧪 Skin Analysis Technology

### Detection Capabilities
- Dark spots and hyperpigmentation
- Skin tone classification (Fitzpatrick scale)
- Severity assessment (mild/moderate/severe)
- Confidence scoring for reliability

### Technical Implementation
- **Color Space Analysis**: RGB, HSV, LAB processing
- **Adaptive Thresholding**: Dynamic spot detection
- **Morphological Operations**: Noise reduction and refinement
- **Face Detection**: Haar cascade classifiers

## 🛍️ Korean Skincare Integration

### Featured Brands
- **AXIS-Y** - Niacinamide serums and treatments
- **Goodal** - Vitamin C and brightening products
- **SKIN1004** - Centella-based gentle formulations
- **Haruharu Wonder** - Tranexamic acid solutions
- **ROUND LAB** - Multi-active brightening serums

### Recommendation Engine
- Ingredient-based matching
- Skin type compatibility
- Budget optimization
- Efficacy prioritization

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/analysis/upload` | POST | Upload image for analysis |
| `/api/analysis/{id}/recommendations` | GET | Get product recommendations |
| `/api/users/{id}/progress` | GET | Retrieve progress data |
| `/api/products` | GET | List all products |
| `/docs` | GET | Interactive API documentation |

## 🐳 Docker Deployment

### Using Docker Compose

```bash
# Build and start all services
docker-compose up --build

# Run in background
docker-compose up -d
```

### Individual Containers

```bash
# Backend
docker build -t glow-lab-backend .
docker run -p 8000:8000 glow-lab-backend

# Frontend
docker build -f Dockerfile.frontend -t glow-lab-frontend .
docker run -p 3000:3000 glow-lab-frontend
```

## 📚 Documentation

- **[Technical Specification](glow_lab_technical_specification.md)** - System architecture and design
- **[API Documentation](API.md)** - Complete API reference
- **[Deployment Guide](DEPLOYMENT.md)** - Production deployment instructions

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Korean skincare industry for inspiration and product knowledge
- OpenCV community for computer vision tools
- React and FastAPI teams for excellent frameworks
- Apple for Vision framework and camera technology

## 📞 Support

For questions and support, please open an issue on GitHub or contact the development team.

---

**Built with ❤️ by Manus AI for GLOW LAB**
