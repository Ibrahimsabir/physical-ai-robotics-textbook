from fastapi import APIRouter, HTTPException, Depends, Request
from pydantic import BaseModel
from typing import List, Dict, Optional
from ..services.rag_service import RAGService
from ..utils.database import get_db
from sqlalchemy.orm import Session
import logging
import uuid
from datetime import datetime

router = APIRouter()
logger = logging.getLogger(__name__)

# Pydantic models for request/response
class ChatMessageRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatMessageResponse(BaseModel):
    session_id: str
    response: str
    sources: List[str]

class ChatSessionResponse(BaseModel):
    session_id: str
    messages: List[Dict]

@router.post("/{textbook_id}/message", response_model=ChatMessageResponse)
async def send_chat_message(
    textbook_id: str,
    request: ChatMessageRequest,
    db: Session = Depends(get_db)
):
    """
    Send a message to the RAG chatbot for a specific textbook
    """
    try:
        logger.info(f"Processing chat message for textbook {textbook_id}")

        # Initialize RAG service
        rag_service = RAGService()

        # If no session_id provided, create a new one
        session_id = request.session_id or str(uuid.uuid4())

        # Get answer from RAG service
        result = rag_service.answer_question(request.message, textbook_id)

        logger.info(f"Generated response for session {session_id}")
        return ChatMessageResponse(
            session_id=session_id,
            response=result["answer"],
            sources=result["sources"]
        )
    except Exception as e:
        logger.error(f"Error processing chat message: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error processing chat message: {str(e)}")

@router.get("/{textbook_id}/session/{session_id}", response_model=ChatSessionResponse)
async def get_chat_session(
    textbook_id: str,
    session_id: str,
    db: Session = Depends(get_db)
):
    """
    Get chat session history
    """
    try:
        # In a real implementation, this would fetch from database
        # For now, return a placeholder response
        logger.info(f"Fetching chat session {session_id} for textbook {textbook_id}")

        # Placeholder response - in a real implementation, we would fetch actual messages
        return ChatSessionResponse(
            session_id=session_id,
            messages=[
                {
                    "message_id": str(uuid.uuid4()),
                    "role": "assistant",
                    "content": "This is a placeholder for chat history. In a real implementation, this would contain the actual conversation history.",
                    "timestamp": datetime.now().isoformat()
                }
            ]
        )
    except Exception as e:
        logger.error(f"Error fetching chat session {session_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error fetching chat session: {str(e)}")