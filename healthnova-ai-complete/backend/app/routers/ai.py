from fastapi import APIRouter,Depends,HTTPException
from app.core.auth import current_user
router=APIRouter(prefix="/api/v1/ai",tags=["AI"])
modules={"deepderm":"Skin","hair":"Hair/scalp","body":"Body","alzmind":"MRI/DICOM/NIfTI","sentis":"Orchestration"}
@router.get("/modules")
def list_modules(u=Depends(current_user)):return [{"key":k,"name":v,"status":"not_configured"} for k,v in modules.items()]
@router.post("/{module}/analyze")
def analyze(module:str,u=Depends(current_user)):
 if module not in modules:raise HTTPException(404,"Unknown module")
 return {"status":"not_configured","module":module,"result":None,"message":"No validated model is configured; no medical finding has been generated."}
