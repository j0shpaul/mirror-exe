# 🪞 mirror.exe

> "tell it how you feel. it tells you who you are."

A mood intelligence web app that detects your emotional state using a locally-hosted ML model and generates a full immersive experience — psychological insights, coping strategies, and mood-matched music.

## ✨ Features

- 🧠 Real ML emotion detection (6 emotions, 99%+ accuracy)
- 🎭 Full page theme transforms per mood
- 📖 Psychology insights — what your emotion means, pros, cons
- 🛠️ Coping strategies tailored to your mood
- 🎵 Spotify playlist embedded for each emotion
- 🐳 Microservices architecture with Docker
- ☸️ Kubernetes ready

## 🏗️ Architecture
mirror.exe/
├── api-gateway/        → FastAPI (port 8000)
├── mood-analyzer/      → FastAPI + HuggingFace ML (port 8001)
├── insight-service/    → FastAPI + Psychology data (port 8002)
├── playlist-service/   → FastAPI + Spotify (port 8003)
└── frontend-app/       → React (port 3000)

## 🚀 Running locally

**Start each service:**
```bash
cd mood-analyzer && python3 -m uvicorn main:app --port 8001
cd insight-service && python3 -m uvicorn main:app --port 8002
cd playlist-service && python3 -m uvicorn main:app --port 8003
cd api-gateway && python3 -m uvicorn main:app --port 8000
cd frontend-app && npm start
```

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, HuggingFace Transformers, PyTorch
- **Frontend:** React, Canvas API, CSS animations
- **ML Model:** distilbert-base-uncased-emotion
- **DevOps:** Docker, Kubernetes (Minikube)
