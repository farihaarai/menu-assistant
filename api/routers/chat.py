from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud
from app.ai_service import get_ai_response
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    # Get full menu from database as formatted text
    menu_text = crud.get_menu_as_text(db)

    # Get AI response
    reply = get_ai_response(
        menu_text=menu_text,
        user_message=request.message,
        conversation_history=request.conversation_history
    )

    return ChatResponse(reply=reply)