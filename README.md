# Backend API with Docker 🚀

## 📌 Project Overview

This project demonstrates how to build a simple backend API using FastAPI and deploy it using Docker.

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Uvicorn
* Docker

---

## 📂 Project Structure

```
backend-docker-app/
│── app.py
│── requirements.txt
│── Dockerfile
│── README.md
```

---

## ⚙️ API Endpoints

### 1. Home Endpoint

```
GET /
```

Response:

```
{
  "message": "Hello World"
}
```

---

### 2. Data Endpoint

```
GET /data
```

Response:

```
{
  "name": "Yaswanth",
  "status": "working"
}
```

---

## ▶️ Run Locally

### Step 1: Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install dependencies

```
pip install -r requirements.txt
```

### Step 3: Run server

```
uvicorn app:app --reload
```

---

## 🐳 Docker Setup

### Build Docker Image

```
docker build -t backend-docker-app .
```

### Run Docker Container

```
docker run -p 8000:8000 backend-docker-app
```

---

## 🌐 Access API

* http://localhost:8000
* http://localhost:8000/data

---

## 📦 GitHub Repository

All source code and screencast video are available in this repository.

---

## 👤 Author

Yaswanth

---

## ✅ Conclusion

This project demonstrates:

* Building a backend API
* Containerizing using Docker
* Running applications inside containers
