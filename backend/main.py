import uuid
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

# --- Schemas ---

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: str
    completed: bool = False
    created_at: datetime

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class StudySessionBase(BaseModel):
    task_id: str
    duration_minutes: int = Field(..., gt=0)

class StudySessionCreate(StudySessionBase):
    pass

class StudySession(StudySessionBase):
    id: str
    timestamp: datetime

class Stats(BaseModel):
    total_tasks: int
    completed_tasks: int
    total_study_minutes: int
    sessions_count: int

# --- Application Initialization ---

app = FastAPI(
    title="Study Tracker API",
    description="API for managing tasks and tracking study sessions.",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demonstration purposes
# In production, these would be replaced by a database layer
tasks_db: List[Task] = []
sessions_db: List[StudySession] = []

# --- Endpoints: Tasks ---

@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    return tasks_db

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(task_data: TaskCreate):
    new_task = Task(
        id=str(uuid.uuid4()),
        title=task_data.title,
        description=task_data.description,
        completed=False,
        created_at=datetime.utcnow()
    )
    tasks_db.append(new_task)
    return new_task

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: str, task_update: TaskUpdate):
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            update_data = task_update.dict(exclude_unset=True)
            updated_task = task.copy(update=update_data)
            tasks_db[i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str):
    global tasks_db
    initial_length = len(tasks_db)
    tasks_db = [t for t in tasks_db if t.id != task_id]
    if len(tasks_db) == initial_length:
        raise HTTPException(status_code=404, detail="Task not found")
    return None

# --- Endpoints: Study Sessions ---

@app.get("/sessions", response_model=List[StudySession])
async def get_sessions():
    return sessions_db

@app.post("/sessions", response_model=StudySession, status_code=status.HTTP_201_CREATED)
async def create_session(session_data: StudySessionCreate):
    # Verify task exists
    if not any(t.id == session_data.task_id for t in tasks_db):
        raise HTTPException(status_code=400, detail="Cannot log session for non-existent task")
    
    new_session = StudySession(
        id=str(uuid.uuid4()),
        task_id=session_data.task_id,
        duration_minutes=session_data.duration_minutes,
        timestamp=datetime.utcnow()
    )
    sessions_db.append(new_session)
    return new_session

# --- Endpoints: Statistics ---

@app.get("/stats", response_model=Stats)
async def get_stats():
    total_tasks = len(tasks_db)
    completed_tasks = sum(1 for t in tasks_db if t.completed)
    total_study_minutes = sum(s.duration_minutes for s in sessions_db)
    sessions_count = len(sessions_db)
    
    return Stats(
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        total_study_minutes=total_study_minutes,
        sessions_count=sessions_count
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)