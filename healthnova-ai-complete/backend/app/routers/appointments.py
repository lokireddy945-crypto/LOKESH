from fastapi import APIRouter,Depends,HTTPException
from app.core.auth import current_user
from app.schemas import AppointmentCreate
router=APIRouter(prefix="/api/v1/appointments",tags=["Appointments"])
@router.post("")
def request(p:AppointmentCreate,u=Depends(current_user)):
 if p.ends_at<=p.starts_at:raise HTTPException(422,"End must be after start")
 return {"status":"workflow_not_connected","message":"Appointment database persistence and doctor verification must be configured."}
@router.get("")
def list_mine(u=Depends(current_user)):return []
