from fastapi import APIRouter,Depends,HTTPException
from app.core.auth import current_user
router=APIRouter(prefix="/api/v1/admin",tags=["Admin"])
@router.get("/status")
def status(u=Depends(current_user)):
 if u["claims"].get("app_metadata",{}).get("role")!="admin":raise HTTPException(403,"Admin role required")
 return {"status":"ready","message":"Admin operations require audited implementation."}
