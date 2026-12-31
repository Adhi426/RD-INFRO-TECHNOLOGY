<div align="center">

# 🚀 RD INFRO TECHNOLOGY
### Software Development Internship — Task 3: Tech Stack Finalization & Project Setup

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Adhi426-181717?style=for-the-badge&logo=github&logoColor=white)

**A clean, containerized, production-ready base architecture built for the RD Infro Technology Software Development Internship.**

[Explore Docs](#-interactive-api-documentation) • [Quick Start](#-quick-start-guide) • [Project Structure](#-project-architecture) • [Docker Setup](#-docker-deployment)

</div>

---

## 📌 Overview

This repository houses the implementation for **Task 3: Tech Stack Finalization & Project Setup** under the **RD INFRO TECHNOLOGY** Software Development Internship.

The goal of this task is to establish a scalable, modular, and developer-friendly foundation—complete with a high-performance REST API, clean directory separation, environment isolation, and containerization.

---

## 🛠️ Finalized Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend** | **FastAPI (Python)** | High-performance async REST API with automatic OpenAPI/Swagger docs |
| **Validation** | **Pydantic** | Type-safe request/response schemas and data validation |
| **Server** | **Uvicorn** | Lightning-fast ASGI web server |
| **Containerization** | **Docker** | Consistent runtime environment across development and deployment |
| **Version Control** | **Git & GitHub** | Source tracking, branching, and collaborative workflow |
| **Frontend (Planned)** | **React / Next.js + Tailwind CSS** | Modular, responsive UI consuming backend REST endpoints |
| **Database (Planned)** | **SQLite / PostgreSQL** | Lightweight local development transitioning to production RDBMS |

---

## 📂 Project Architecture

```text
RD INFRO TECHNOLOGY/
├── backend/
│   ├── main.py                # FastAPI application entry point & routes
│   ├── requirements.txt       # Pinned Python dependencies
│   └── Dockerfile             # Container build configuration
├── .gitignore                 # Excludes venv, cache, and local artifacts
└── README.md                  # Project documentation
```

---

## ⚡ Quick Start Guide

### 1. Clone the Repository
```bash
git clone [https://github.com/Adhi426/RD-INFRO-TECHNOLOGY.git](https://github.com/Adhi426/RD-INFRO-TECHNOLOGY.git)
cd "RD INFRO TECHNOLOGY/backend"
```

### 2. Set Up Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Run the Development Server
```bash
python -m uvicorn main:app --reload
```
The API will be live at: **`http://127.0.0.1:8000`**

---

## 🔍 Interactive API Documentation

Once the server is running, explore and test all endpoints directly in your browser:

* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc:** `http://127.0.0.1:8000/redoc`

### Available Endpoints

| Method | Endpoint | Description |
| :---: | :--- | :--- |
| `GET` | `/` | Service health check & internship metadata |
| `GET` | `/api/tasks` | Returns structured list of sample internship tasks |

---

## 🐳 Docker Deployment

Build and run the backend container anywhere without manual environment setup:

```bash
cd backend
docker build -t rd-infro-api .
docker run -d -p 8000:8000 rd-infro-api
```

---

## 🗺️ Roadmap

- [x] Finalize backend framework & project architecture
- [x] Set up isolated Python virtual environment & pinned dependencies
- [x] Implement base FastAPI health & task endpoints
- [x] Add Docker containerization support
- [ ] Integrate SQLite/PostgreSQL persistence layer
- [ ] Connect frontend UI (React / Next.js)

---

## 👤 Author

**N. Adhithya**  
*B.Tech IT — V.S.B. Engineering College*

[![GitHub](https://img.shields.io/badge/GitHub-Adhi426-181717?style=flat-square&logo=github)](https://github.com/Adhi426)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/adhithyanavaneethakrishnan)

---

<div align="center">

Submitted as part of the **RD INFRO TECHNOLOGY** Software Development Internship  
`#RDINFROTECH` `#internship` `#SoftwareDevelopment` `#FastAPI`

</div>
