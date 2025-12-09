from fastapi import FastAPI
from .api import textbook_routes, auth_routes, chat_routes, personalization_routes, translation_routes
from .utils import error_handlers, logging_config
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="Physical AI Textbook Generation API",
    description="API for generating and managing Physical AI textbooks with integrated chatbot",
    version="1.0.0"
)

# Include API routes
app.include_router(textbook_routes.router, prefix="/api/textbooks", tags=["textbooks"])
app.include_router(auth_routes.router, prefix="/api/auth", tags=["auth"])
app.include_router(chat_routes.router, prefix="/api/chat", tags=["chat"])
app.include_router(personalization_routes.router, prefix="/api/personalization", tags=["personalization"])
app.include_router(translation_routes.router, prefix="/api/translation", tags=["translation"])

# Add error handlers
error_handlers.setup_error_handlers(app)

# Add middleware
logging_config.setup_logging()

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Physical AI Textbook Generation API"}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("src.main:app", host="0.0.0.0", port=port, reload=True)