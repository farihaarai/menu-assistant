from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app import models
from api.routers import menu, chat

# Create all database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Menu Assistant API",
    description="AI-powered restaurant menu assistant backend",
    version="1.0.0"
)

# Allow Streamlit frontend to talk to FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(menu.router, prefix="/menu", tags=["Menu"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])


@app.get("/")
def root():
    return {"message": "Menu Assistant API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}