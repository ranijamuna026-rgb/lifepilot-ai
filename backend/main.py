import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional

# --- Models ---

class AdviceRequest(BaseModel):
    query: str = Field(..., example="How can I improve my daily productivity?")
    context: Optional[dict] = Field(default=None, example={"focus_area": "career", "current_mood": "motivated"})

class AdviceResponse(BaseModel):
    advice: str
    action_items: List[str]
    metadata: dict

# --- App Configuration ---

app = FastAPI(
    title="LifePilot API",
    description="Backend service for LifePilot AI coaching and life management.",
    version="1.0.0"
)

# CORS Middleware configuration
# In production, replace ["*"] with specific origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Routes ---

@app.get("/", tags=["Health Check"])
async def root():
    """
    Root health check endpoint.
    """
    return {
        "status": "online",
        "service": "LifePilot API",
        "version": "1.0.0"
    }

@app.post("/api/advice", response_model=AdviceResponse, tags=["AI Logic"])
async def get_life_advice(request: AdviceRequest):
    """
    Mock endpoint for LifePilot AI logic. 
    Processes user queries and returns structured life coaching advice.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    # Logic Mock: In a real implementation, this would call an LLM (OpenAI/Anthropic)
    # using the context and query provided.
    
    mock_advice = (
        f"LifePilot Analysis: Regarding your concern about '{request.query}', "
        "it is essential to align your daily actions with your long-term values. "
        "Focus on high-leverage activities and maintain consistent routines."
    )
    
    mock_actions = [
        "Audit your calendar for 'shallow work' and replace it with 'deep work' sessions.",
        "Set three non-negotiable goals for tomorrow morning.",
        "Practice a 5-minute mindfulness session to reset cognitive load."
    ]

    return AdviceResponse(
        advice=mock_advice,
        action_items=mock_actions,
        metadata={
            "processed_query": request.query,
            "engine": "lifepilot-mock-v1",
            "timestamp": "2023-10-27T10:00:00Z"
        }
    )

# --- Execution ---

if __name__ == "__main__":
    # To run: python main.py
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)