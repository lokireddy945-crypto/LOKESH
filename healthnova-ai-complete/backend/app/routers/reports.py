from fastapi import APIRouter,Depends
from app.core.auth import current_user
router=APIRouter(prefix="/api/v1/reports",tags=["Reports"])
@router.get("")
def reports(u=Depends(current_user)):return {"items":[],"status":"not_configured","message":"PDF generation and private report storage are not configured."}
