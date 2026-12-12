from fastapi import APIRouter,Depends
from app.core.auth import current_user
from app.schemas import ChatMessage
router=APIRouter(prefix="/api/v1/chatbot",tags=["Assistant"])
@router.post("/message")
def message(p:ChatMessage,u=Depends(current_user)):
 return {"status":"not_configured","message":"HealthNova Assistant provider is not configured. This platform is not for emergencies; contact a qualified healthcare professional for medical advice."}
