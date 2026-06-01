"""
Chat Routes - Conversation endpoints
"""
from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
from typing import Optional
from utils.logger import get_logger
from orchestration.graph import process_message
from memory_engine.reader import read_all_memory

logger = get_logger("aria.api")

router = APIRouter(prefix="/api/chat", tags=["chat"])


class MessageRequest(BaseModel):
    """Chat message request."""
    content: str
    thread_id: Optional[str] = None
    metadata: Optional[dict] = None


class MessageResponse(BaseModel):
    """Chat message response."""
    response: str
    thread_id: str
    timestamp: str


@router.post("/message", response_model=MessageResponse)
async def send_message(request: MessageRequest) -> MessageResponse:
    """
    Send a message to ARIA.

    Args:
        request: Message request

    Returns:
        ARIA response
    """
    try:
        logger.info(f"Chat: Processing message from thread {request.thread_id}")

        # Process through orchestration
        result = await process_message(request.content, request.thread_id)

        if result.get("status") != "ok":
            raise HTTPException(status_code=500, detail=result.get("response"))

        from datetime import datetime
        return MessageResponse(
            response=result.get("response", "No response"),
            thread_id=result.get("thread_id", ""),
            timestamp=datetime.now().isoformat(),
        )

    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time chat.

    Args:
        websocket: WebSocket connection
    """
    try:
        await websocket.accept()
        logger.info("WebSocket connected")

        while True:
            # Receive message
            data = await websocket.receive_json()
            user_message = data.get("message", "")
            thread_id = data.get("thread_id")

            if not user_message:
                continue

            # Process through orchestration
            result = await process_message(user_message, thread_id)

            # Send response
            await websocket.send_json({
                "response": result.get("response"),
                "thread_id": result.get("thread_id"),
                "status": result.get("status"),
            })

    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        await websocket.close(code=1000)


__all__ = ["router"]
