from fastapi import APIRouter, HTTPException, Depends
from typing import List
from motor.motor_asyncio import AsyncIOMotorDatabase
from chat_service import ChatService
from models import ChatMessage, ChatMessageCreate, ChatResponse
from database import get_database

router = APIRouter(prefix="/api/chat", tags=["chat"])
chat_service = ChatService()

@router.post("/message", response_model=ChatResponse)
async def send_message(
    message_data: ChatMessageCreate,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Send a message and get AI response"""
    try:
        bot_response = await chat_service.process_message(
            message_data.message,
            message_data.session_id,
            db
        )
        
        return ChatResponse(
            response=bot_response.message,
            timestamp=bot_response.timestamp
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")

@router.get("/history/{session_id}", response_model=List[ChatMessage])
async def get_chat_history(
    session_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get chat history for a session"""
    try:
        messages = await chat_service.get_chat_history(session_id, db)
        return messages
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving chat history: {str(e)}")