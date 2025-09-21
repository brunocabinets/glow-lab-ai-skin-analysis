# GLOW LAB - AI Skin Analysis Mobile App

**Author:** Manus AI
**Date:** September 20, 2025

## 1. Project Overview

GLOW LAB is a sophisticated mobile application designed for the modern skincare enthusiast. It leverages the power of AI and the high-resolution cameras on the iPhone to provide users with a personalized skin analysis, focusing on the detection of dark spots and hyperpigmentation. The app offers curated Korean skincare product recommendations from the GLOW LAB catalog and allows users to track their skin's improvement over time.

This project was developed to provide GLOW LAB's customers with a tool that is not only technologically advanced but also deeply rooted in the principles of Korean skincare, which emphasizes a proactive and personalized approach to skin health.

## 2. Features

*   **AI-Powered Skin Analysis:** Utilizes on-device machine learning to analyze skin images for dark spots, providing instant and private feedback.
*   **Personalized Recommendations:** Offers a curated selection of GLOW LAB's Korean skincare products tailored to the user's specific skin concerns and type.
*   **Progress Tracking:** Enables users to monitor their skin's journey, visualizing their improvement over time with historical data and progress reports.
*   **User-Friendly Interface:** A beautifully designed and intuitive interface that makes skincare analysis and product discovery a delightful experience.
*   **Secure and Private:** Prioritizes user privacy by performing analysis on the device and ensuring all data is handled securely.

## 3. Technology Stack

The GLOW LAB application is built on a modern and scalable technology stack, ensuring a high-performance and reliable user experience.

| Component | Technology | Description |
|---|---|---|
| **Frontend** | React, Vite, Tailwind CSS, shadcn/ui | A responsive and interactive web-based prototype of the mobile app. |
| **Backend** | Python, FastAPI, PostgreSQL | A high-performance backend for managing user data, product catalogs, and the recommendation engine. |
| **Image Analysis** | Python, OpenCV, Core ML | A sophisticated engine for detecting dark spots and other skin concerns from images. |
| **Deployment** | Docker, AWS (recommended) | The application is designed to be containerized for easy deployment on cloud platforms. |

## 4. Project Structure

```
glow-lab-app/
├── public/                     # Static assets for the React app
├── src/                        # React app source code
│   ├── assets/                 # Images and other assets
│   ├── components/             # React components
│   ├── App.jsx                 # Main application component
│   └── ...
├── skin_analysis_engine.py     # Python script for the image analysis engine
├── backend_server.py           # FastAPI backend server
├── README.md                   # This file
├── DEPLOYMENT.md               # Deployment guide
├── API.md                      # API documentation
└── ...
```

## 5. Documentation

*   **[Technical Specification](glow_lab_technical_specification.md):** A detailed document outlining the system architecture and technical design of the application.
*   **[Deployment Guide](DEPLOYMENT.md):** Step-by-step instructions for deploying the backend server and the frontend application.
*   **[API Documentation](API.md):** A comprehensive guide to the API endpoints and their usage.

## 6. Getting Started

To get started with the GLOW LAB application, please refer to the [Deployment Guide](DEPLOYMENT.md) for instructions on how to set up and run the project.

