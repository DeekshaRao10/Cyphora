# 🛡️ Cyphora AI Platform

Welcome to **Cyphora AI Platform**, a modern, state-of-the-art AI-powered Cybersecurity Operations Center (SOC) and threat analysis system. Cyphora combines rule-based evaluation, geographic indicators, and local Large Language Models (LLMs) to detect, scoring, and mitigate unauthorized login attempts and security threats in real time.

---

## 🏗️ Architecture Overview

Cyphora is designed as a split-stack application with a React-based security dashboard and a FastAPI backend connected to PostgreSQL and Ollama:

```
  ┌──────────────────────────┐
  │   React SOC Dashboard    │ (Vite-powered Single Page App)
  └─────────────┬────────────┘
                │ HTTP / JSON
                ▼
  ┌──────────────────────────┐
  │   FastAPI SecOps API     │ (Python 3.10+, CORS Enabled)
  └──────┬────────────┬──────┘
         │            │
         │ SQL        │ local REST
         ▼            ▼
  ┌──────────────┐  ┌──────────────┐
  │  PostgreSQL  │  │ Ollama (Phi) │ (AI Threat Scoring Engine)
  │   Database   │  └──────────────┘
  └──────────────┘
```

---

## 📂 Repository Structure

The project is structured into three main layers: workspace configurations, the frontend visual dashboard, and the AI-driven backend engine:

```directory
CYPHORAA/
├── cyber-ai-platform/
│   ├── backend/                # FastAPI Application & AI Core
│   │   ├── app/
│   │   │   ├── ai/             # Ollama integration, prompt engineering, decision logic
│   │   │   ├── api/            # API endpoints (login router, alerts, firewall rules)
│   │   │   ├── core/           # Security configurations & database sessions
│   │   │   ├── models/         # SQLAlchemy DB models (Alert, UserProfile, etc.)
│   │   │   └── services/       # IP reputation, Geo-location, & Risk engine pipelines
│   │   ├── Dockerfile          # Container specification
│   │   ├── requirements.txt    # Python dependencies
│   │   └── .env                # App configurations & remote/local AI endpoints
│   │
│   └── frontend/               # React + Vite Client Dashboard
│       ├── src/
│       │   ├── components/     # UI Component library
│       │   ├── pages/          # Layouts & views (Threat Analysis, Login)
│       │   ├── App.jsx         # Dashboard core view & API bindings
│       │   └── index.css       # Core typography & styles
│       ├── package.json        # Frontend dependencies
│       └── vite.config.js      # Build configurations
```

---

## 🚀 Key Features

* **AI Threat Analysis Engine**: Utilizes local LLMs via `Ollama` (`phi3:mini`) to dynamically examine login attempts, context metadata, and output threat scores.
* **Hybrid Defense Pipeline**: Combines strict regex password-strength checks (rule-based validation) with AI heuristics (reasoning engines).
* **SOC Operations Center Dashboard**: Features an interactive UI showcasing complete telemetry: IP address, country localization, threat scores, security decisions (`ALLOW`/`BLOCK`/`REVIEW`), and detailed threat mitigation reasons.
* **Database Logs & Alerts**: Preserves login telemetry, security events, and alert tables in PostgreSQL to enable audit readiness.

---

## 🛠️ Prerequisites

Ensure you have the following installed on your machine:
* **Node.js** (v18 or higher) & **npm**
* **Python** (v3.10 or higher)
* **PostgreSQL** Database
* **Ollama** (Running locally or hosted)

---

## ⚡ Setup & Run Instructions

### 1. Model Setup (Ollama)
First, download and start Ollama on your system:
```bash
# Pull the required AI model
ollama run phi3:mini
```
Ensure your Ollama server is running (usually binds to `http://localhost:11434` or configured remotely).

---

### 2. Backend Setup (FastAPI)
Navigate to the backend directory:
```bash
cd cyber-ai-platform/backend
```

1. **Configure Environment Variables**:
   Create a `.env` file (or adjust the existing one) with your credentials:
   ```env
   # Database
   DATABASE_URL=postgresql://postgres:admin123@localhost:5432/cyber_ai_db

   # JWT / Security
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30

   # Ollama Configuration
   OLLAMA_HOST=http://localhost:11434
   OLLAMA_MODEL="phi3:mini"
   ```

2. **Install Python dependencies**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Launch the API server**:
   ```bash
   uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```

---

### 3. Frontend Setup (React + Vite)
Navigate to the frontend directory:
```bash
cd ../frontend
```

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Launch the development server**:
   ```bash
   npm run dev
   ```
   Open your browser and navigate to `http://localhost:5173` to interact with the Security Operations Center.

---

### 🐳 Running with Docker
You can also build the application container directly:
```bash
docker build -t cyber-ai-backend -f cyber-ai-platform/backend/Dockerfile .
docker run -p 8000:8000 cyber-ai-backend
```

---

## 📄 License
This project is proprietary and confidential. All rights reserved.
