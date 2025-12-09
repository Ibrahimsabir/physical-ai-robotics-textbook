from fastapi import APIRouter, HTTPException, Depends, Request
from pydantic import BaseModel
from typing import List, Dict, Optional
from ..services.textbook_generation_service import TextbookGenerationService
from ..utils.database import get_db
from sqlalchemy.orm import Session
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# Pydantic models for request/response
class ExerciseData(BaseModel):
    title: str
    description: str
    difficulty_level: str = "medium"

class MCQData(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    explanation: Optional[str] = None

class GlossaryTermData(BaseModel):
    term: str
    definition: str

class ChapterData(BaseModel):
    title: str
    content: str
    learning_outcomes: List[str]
    chapter_number: int
    exercises: Optional[List[ExerciseData]] = []
    mcqs: Optional[List[MCQData]] = []
    glossary: Optional[List[GlossaryTermData]] = []

class GenerateTextbookRequest(BaseModel):
    title: str
    description: Optional[str] = None
    chapters: List[ChapterData]
    include_exercises: bool = True
    include_mcqs: bool = True
    include_glossary: bool = True

class GenerateTextbookResponse(BaseModel):
    textbook_id: str
    title: str
    status: str
    download_url: Optional[str] = None

@router.post("/generate", response_model=GenerateTextbookResponse)
async def generate_textbook(
    request: GenerateTextbookRequest,
    db: Session = Depends(get_db)
):
    """
    Generate a complete textbook structure with all components
    """
    try:
        logger.info(f"Generating textbook: {request.title}")

        service = TextbookGenerationService(db)
        result = service.generate_textbook(
            title=request.title,
            description=request.description or "",
            chapters_data=[
                {
                    "title": chapter.title,
                    "content": chapter.content,
                    "learning_outcomes": chapter.learning_outcomes,
                    "chapter_number": chapter.chapter_number,
                    "exercises": [ex.model_dump() for ex in chapter.exercises] if chapter.exercises else [],
                    "mcqs": [mcq.model_dump() for mcq in chapter.mcqs] if chapter.mcqs else [],
                    "glossary": [term.model_dump() for term in chapter.glossary] if chapter.glossary else []
                }
                for chapter in request.chapters
            ],
            include_exercises=request.include_exercises,
            include_mcqs=request.include_mcqs,
            include_glossary=request.include_glossary
        )

        logger.info(f"Successfully generated textbook: {result['textbook_id']}")
        return GenerateTextbookResponse(**result)
    except Exception as e:
        logger.error(f"Error generating textbook: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error generating textbook: {str(e)}")

@router.get("/{textbook_id}")
async def get_textbook(
    textbook_id: str,
    db: Session = Depends(get_db)
):
    """
    Get textbook details by ID
    """
    try:
        # In a real implementation, we would fetch from database
        # For now, return a placeholder response
        return {
            "textbook_id": textbook_id,
            "title": f"Textbook {textbook_id}",
            "status": "available"
        }
    except Exception as e:
        logger.error(f"Error fetching textbook {textbook_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error fetching textbook: {str(e)}")

@router.get("/{textbook_id}/download")
async def download_textbook(
    textbook_id: str,
    db: Session = Depends(get_db)
):
    """
    Download textbook in Docusaurus format
    """
    try:
        # In a real implementation, this would return the generated Docusaurus files
        # For now, return a placeholder response
        return {
            "textbook_id": textbook_id,
            "download_url": f"/downloads/{textbook_id}/textbook.zip",
            "status": "ready"
        }
    except Exception as e:
        logger.error(f"Error downloading textbook {textbook_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error downloading textbook: {str(e)}")