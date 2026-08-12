from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="📅 Event Registration",
    description="Simple Event Registration API",
    version="1.0.0"
)


# Registration data model
class Registration(BaseModel):
    name: str
    email: str
    phone: str
    event: str


# Home page
@app.get("/")
def home():
    return {
        "message": "📅 Event Registration",
        "event": "Tech Innovation 2026",
        "date": "September 20, 2026",
        "time": "10:00 AM - 4:00 PM",
        "location": "Hyderabad",
        "registration": "Visit /docs to register"
    }


# Event information
@app.get("/event")
def event_details():
    return {
        "event_name": "Tech Innovation 2026",
        "date": "September 20, 2026",
        "time": "10:00 AM - 4:00 PM",
        "location": "Hyderabad",
        "available_events": [
            "Tech Innovation 2026",
            "AI Workshop",
            "Web Development Seminar"
        ]
    }


# Registration endpoint
@app.post("/register")
def register(registration: Registration):

    return {
        "status": "success",
        "message": f"Registration successful! 🎉",
        "participant": registration.name,
        "email": registration.email,
        "phone": registration.phone,
        "event": registration.event
    }


# Run the server
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )