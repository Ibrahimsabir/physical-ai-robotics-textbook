from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from ..services.translation_service import TranslationService
from ..utils.database import get_db
from sqlalchemy.orm import Session
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# Pydantic models for request/response
class TranslateChapterRequest(BaseModel):
    target_language: str = "ur"  # Default to Urdu

class TranslateChapterResponse(BaseModel):
    chapter_id: str
    translated_content: str
    language: str

@router.post("/{chapter_id}/translate", response_model=TranslateChapterResponse)
async def translate_chapter(
    chapter_id: str,
    request: TranslateChapterRequest,
    db: Session = Depends(get_db)
):
    """
    Translate chapter content to the specified language
    """
    try:
        logger.info(f"Translating chapter {chapter_id} to {request.target_language}")

        service = TranslationService()
        result = service.translate_content(content=f"Sample chapter content for chapter {chapter_id}", target_language=request.target_language)

        logger.info(f"Successfully translated chapter {chapter_id} to {request.target_language}")
        return TranslateChapterResponse(
            chapter_id=chapter_id,
            translated_content=result["translated_content"],
            language=result["language"]
        )
    except ValueError as e:
        logger.warning(f"Translation failed for chapter {chapter_id}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error translating chapter {chapter_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error translating chapter: {str(e)}")