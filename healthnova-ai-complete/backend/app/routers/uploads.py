from fastapi import APIRouter,Depends,UploadFile,File,HTTPException
from app.core.auth import current_user
router=APIRouter(prefix="/api/v1/uploads",tags=["Uploads"])
@router.post("")
async def upload(file:UploadFile=File(...),u=Depends(current_user)):
 raise HTTPException(503,"Private Supabase Storage signed-upload flow must be configured before uploads are enabled.")
