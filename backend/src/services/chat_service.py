from sqlmodel import Session
from typing import Dict, Any, Optional
from ..models.conversation import Conversation, ConversationCreate
from ..models.message import Message, MessageCreate
from ..models.user import User
from .ai_handler import AIHandler
from datetime import datetime


class ChatService:
    def __init__(self, session: Session, current_user: User):
        self.session = session
        self.current_user = current_user
        self.ai_handler = AIHandler(session, current_user)

    def process_message(self, message: str, conversation_id: Optional[int] = None):
        """
        Process a chat message and return a response.
        
        Args:
            message: The user's message
            conversation_id: Optional existing conversation ID
            
        Returns:
            Dictionary with conversation_id, response, and optional tool_calls
        """
        # Get or create conversation
        if conversation_id:
            conversation = self.session.get(Conversation, conversation_id)
            if not conversation or conversation.user_id != self.current_user.id:
                raise ValueError("Invalid conversation ID or unauthorized access")
        else:
            # Create new conversation
            conversation_data = ConversationCreate(user_id=self.current_user.id)
            conversation = Conversation.from_orm(conversation_data)
            self.session.add(conversation)
            self.session.commit()
            self.session.refresh(conversation)
        
        # Save user's message
        user_message = Message(
            conversation_id=conversation.id,
            role="user",
            content=message
        )
        self.session.add(user_message)
        self.session.commit()
        
        # Process the message with AI
        ai_response = self.ai_handler.process_natural_language(message, conversation.id)
        response_text = ai_response["response"]
        
        # Save assistant's response
        assistant_message = Message(
            conversation_id=conversation.id,
            role="assistant",
            content=response_text
        )
        self.session.add(assistant_message)
        self.session.commit()
        
        return {
            "conversation_id": conversation.id,
            "response": response_text,
            "tool_calls": ai_response.get("tool_calls", [])
        }

    def get_conversation_history(self, conversation_id: int):
        """
        Retrieve the conversation history for a given conversation ID.
        
        Args:
            conversation_id: The ID of the conversation to retrieve
            
        Returns:
            List of messages in the conversation
        """
        conversation = self.session.get(Conversation, conversation_id)
        if not conversation or conversation.user_id != self.current_user.id:
            raise ValueError("Invalid conversation ID or unauthorized access")
        
        messages = self.session.query(Message).filter(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at).all()
        
        return messages