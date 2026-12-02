from fastapi import FastAPI
import uvicorn
import os

app = FastAPI()
tasks_db = []

@app.get("/")
def read_root():
    return {"message": "Updated version 2.0!"}

@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks_db}

@app.post("/tasks")
def create_task(title: str):
    task = {"id": len(tasks_db) + 1, "title": title}
    tasks_db.append(task)
    print(f"LOG: Created task: {title}")
    return task

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
