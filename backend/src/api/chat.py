from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Optional
from pydantic import BaseModel
from ..core.database import get_session
from ..models.conversation import Conversation, ConversationCreate
from ..models.message import Message, MessageCreate
from ..models.user import User
from ..core.security import get_current_user
from ..services.chat_service import ChatService


router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None


class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: Optional[list] = []


@router.post("/{user_id}", response_model=ChatResponse)
def chat(
    user_id: int,
    chat_request: ChatRequest,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """
    Chat endpoint for interacting with the AI assistant.

    Args:
        user_id: User ID for the chat session
        chat_request: Chat message and optional conversation ID
        session: Database session
        current_user: Current authenticated user (for authorization)

    Returns:
        Chat response with conversation ID and optional tool calls
    """
    # Verify that the user_id matches the current user's ID for security
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this user's chat"
        )
    
    chat_service = ChatService(session, current_user)
    response = chat_service.process_message(
        message=chat_request.message,
        conversation_id=chat_request.conversation_id
    )
    
    return ChatResponse(
        conversation_id=response["conversation_id"],
        response=response["response"],
        tool_calls=response.get("tool_calls", [])
    )