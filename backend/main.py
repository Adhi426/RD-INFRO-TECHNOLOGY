from fastapi import FastAPI

app = FastAPI(title="RD Infro Technology - Task Tracker API")

@app.get("/")
def health_check():
    return {"status": "online", "project": "RD INFRO TECHNOLOGY Internship Setup"}

@app.get("/api/tasks")
def get_sample_tasks():
    return [
        {"id": 1, "title": "Tech Stack Finalization", "status": "Completed"},
        {"id": 2, "title": "Project Setup & Docker", "status": "In Progress"},
    ]