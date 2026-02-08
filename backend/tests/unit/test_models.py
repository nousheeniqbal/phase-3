import pytest
from sqlmodel import Session, create_engine
from src.models.conversation import Conversation, ConversationCreate
from src.models.message import Message, MessageCreate, MessageRole
from src.models.user import User


def test_conversation_model():
    """Test Conversation model creation and properties."""
    # Create a conversation
    conversation_data = ConversationCreate(user_id=1)
    conversation = Conversation.from_orm(conversation_data)
    
    assert conversation.user_id == 1
    assert conversation.id is None  # Will be set by DB


def test_message_model():
    """Test Message model creation and properties."""
    # Create a message
    message_data = MessageCreate(
        conversation_id=1,
        role=MessageRole.user,
        content="Test message content"
    )
    message = Message.from_orm(message_data)
    
    assert message.conversation_id == 1
    assert message.role == MessageRole.user
    assert message.content == "Test message content"
    assert message.id is None  # Will be set by DB


def test_message_role_enum():
    """Test MessageRole enum values."""
    assert MessageRole.user.value == "user"
    assert MessageRole.assistant.value == "assistant"
    
    # Test that we can create messages with both roles
    user_message = MessageCreate(
        conversation_id=1,
        role=MessageRole.user,
        content="User message"
    )
    assert user_message.role == MessageRole.user
    
    assistant_message = MessageCreate(
        conversation_id=1,
        role=MessageRole.assistant,
        content="Assistant message"
    )
    assert assistant_message.role == MessageRole.assistant