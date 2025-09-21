# GLOW LAB API Documentation

**Author:** Manus AI
**Date:** September 20, 2025

## 1. Introduction

This document provides a comprehensive guide to the GLOW LAB API. The API is built with FastAPI and provides endpoints for user management, skin analysis, product recommendations, and progress tracking.

**Base URL:** `http://localhost:8000`

## 2. Authentication

The API uses JWT (JSON Web Tokens) for secure authentication. All requests to protected endpoints must include an `Authorization` header with a valid JWT.

`Authorization: Bearer <your_jwt_token>`

## 3. Endpoints

### 3.1. User Management

#### `POST /api/users/profile`

Create or update a user profile.

**Request Body:**

```json
{
  "name": "string",
  "age_range": "string",
  "skin_type": "string",
  "primary_concerns": [
    "string"
  ],
  "sensitivity_level": "string"
}
```

**Response:**

```json
{
  "user_id": "string",
  "status": "success"
}
```

#### `GET /api/users/{user_id}/profile`

Retrieve a user's profile.

**Path Parameters:**

*   `user_id` (string): The ID of the user.

**Response:**

```json
{
  "name": "string",
  "age_range": "string",
  "skin_type": "string",
  "primary_concerns": [
    "string"
  ],
  "sensitivity_level": "string"
}
```

### 3.2. Skin Analysis

#### `POST /api/analysis/upload`

Upload a skin image for analysis.

**Request Body:**

*   `file`: The image file to be analyzed (multipart/form-data).
*   `user_id` (string, optional): The ID of the user.
*   `skin_type` (string, optional): The user's skin type.

**Response:**

```json
{
  "analysis_id": "string",
  "timestamp": "string",
  "dark_spots_count": "integer",
  "severity": "string",
  "confidence_score": "float",
  "skin_tone": "string",
  "concerns": [
    "string"
  ],
  "detected_regions": [
    {
      "x": "integer",
      "y": "integer",
      "width": "integer",
      "height": "integer"
    }
  ]
}
```

### 3.3. Product Recommendations

#### `GET /api/analysis/{analysis_id}/recommendations`

Get product recommendations based on a skin analysis.

**Path Parameters:**

*   `analysis_id` (string): The ID of the analysis.

**Query Parameters:**

*   `budget_max` (float, optional): The maximum budget for recommended products.

**Response:**

```json
{
  "analysis_id": "string",
  "recommendations": [
    {
      "name": "string",
      "brand": "string",
      "ingredients": [
        "string"
      ],
      "price": "float",
      "rating": "float",
      "concerns": [
        "string"
      ],
      "skin_types": [
        "string"
      ],
      "description": "string"
    }
  ],
  "total_count": "integer"
}
```

### 3.4. Progress Tracking

#### `GET /api/users/{user_id}/progress`

Retrieve a user's progress tracking data.

**Path Parameters:**

*   `user_id` (string): The ID of the user.

**Response:**

```json
{
  "user_id": "string",
  "entries": [
    {
      "date": "string",
      "dark_spots_count": "integer",
      "severity": "string",
      "improvement_percentage": "float"
    }
  ],
  "overall_improvement": "float",
  "trend": "string"
}
```

## 4. Error Handling

The API uses standard HTTP status codes to indicate the success or failure of a request. In case of an error, the response body will contain a JSON object with a `detail` key providing more information about the error.

*   **400 Bad Request:** The request was malformed or invalid.
*   **404 Not Found:** The requested resource was not found.
*   **500 Internal Server Error:** An unexpected error occurred on the server.

