from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import User, Member
from app.routers import user, member

# Database tables yaratish
Base.metadata.create_all(bind=engine)

# FastAPI app yaratish
app = FastAPI(
    title="Gym Membership API",
    description="Simple Gym membership management system",
    version="1.0.0"
)

# CORS middleware (frontend lar uchun)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Hammaning request qilishiga ruxsat
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers ulash
app.include_router(user.router)
app.include_router(member.router)


# ===== ROOT ENDPOINT =====

@app.get("/")
def root():
    """
    API root endpoint.
    Swagger docs: /docs
    """
    return {
        "message": "Welcome to Gym Membership API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint.
    """
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
