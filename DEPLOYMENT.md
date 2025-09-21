# GLOW LAB Application Deployment Guide

**Author:** Manus AI
**Date:** September 20, 2025

## 1. Introduction

This guide provides step-by-step instructions for deploying the GLOW LAB application, which consists of a React frontend and a FastAPI backend. The recommended deployment strategy involves using Docker to containerize the application components for portability and scalability.

## 2. Prerequisites

Before you begin, ensure you have the following installed on your deployment server:

*   Docker and Docker Compose
*   Git
*   Python 3.9+
*   Node.js and npm

## 3. Backend Deployment (FastAPI)

### 3.1. Dockerizing the Backend

Create a `Dockerfile` in the project root for the backend:

```Dockerfile
# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application's code
COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "backend_server:app", "--host", "0.0.0.0", "--port", "8000"]
```

Create a `requirements.txt` file:

```
fastapi
uvicorn
python-multipart
opencv-python
numpy
```

### 3.2. Building and Running the Backend Container

1.  **Build the Docker image:**

    ```bash
    docker build -t glow-lab-backend .
    ```

2.  **Run the Docker container:**

    ```bash
    docker run -d -p 8000:8000 --name glow-lab-backend-container glow-lab-backend
    ```

## 4. Frontend Deployment (React)

### 4.1. Dockerizing the Frontend

Create a `Dockerfile.frontend` in the project root:

```Dockerfile
# Use an official Node.js runtime as a parent image
FROM node:18

# Set the working directory in the container
WORKDIR /app

# Copy package.json and package-lock.json
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the application's code
COPY . .

# Build the app for production
RUN npm run build

# Serve the app using a static file server
RUN npm install -g serve

# Expose the port the app runs on
EXPOSE 3000

# Command to run the application
CMD ["serve", "-s", "dist", "-l", "3000"]
```

### 4.2. Building and Running the Frontend Container

1.  **Build the Docker image:**

    ```bash
    docker build -f Dockerfile.frontend -t glow-lab-frontend .
    ```

2.  **Run the Docker container:**

    ```bash
    docker run -d -p 3000:3000 --name glow-lab-frontend-container glow-lab-frontend
    ```

## 5. Using Docker Compose (Recommended)

For a more streamlined deployment, you can use Docker Compose to manage both the frontend and backend services.

Create a `docker-compose.yml` file in the project root:

```yaml
version: '3.8'

services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    environment:
      - PYTHONUNBUFFERED=1

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

To start the application, run:

```bash
docker-compose up --build
```

## 6. Accessing the Application

*   **Backend API:** `http://localhost:8000`
*   **Frontend Application:** `http://localhost:3000`

## 7. Conclusion

This guide provides a basic framework for deploying the GLOW LAB application. For a production environment, you should consider using a managed database service, a reverse proxy like Nginx, and a robust cloud platform such as AWS, Google Cloud, or Azure for hosting the containers.
