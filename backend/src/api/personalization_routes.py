from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from ..services.personalization_service import PersonalizationService
from ..utils.database import get_db
from sqlalchemy.orm import Session
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# Pydantic models for request/response
class PersonalizeChapterRequest(BaseModel):
    user_id: str

class PersonalizeChapterResponse(BaseModel):
    chapter_id: str
    personalized_content: str
    adaptation_notes: List[str]

@router.post("/{chapter_id}/personalize", response_model=PersonalizeChapterResponse)
async def personalize_chapter(
    chapter_id: str,
    request: PersonalizeChapterRequest,
    db: Session = Depends(get_db)
):
    """
    Personalize a chapter based on user profile
    """
    try:
        logger.info(f"Personalizing chapter {chapter_id} for user {request.user_id}")

        service = PersonalizationService(db)
        result = service.personalize_chapter_content(chapter_id, request.user_id)

        logger.info(f"Successfully personalized chapter {chapter_id}")
        return PersonalizeChapterResponse(**result)
    except ValueError as e:
        logger.warning(f"Personalization failed for chapter {chapter_id}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error personalizing chapter {chapter_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error personalizing chapter: {str(e)}")