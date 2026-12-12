from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from app.core.auth import current_user
from app.database import db_session
from app.models import Assessment
from app.schemas import AssessmentCreate
router=APIRouter(prefix="/api/v1/assessments",tags=["Assessments"])
@router.post("")
def create(p:AssessmentCreate,u=Depends(current_user),db:Session=Depends(db_session)):
 x=Assessment(patient_id=UUID(u["id"]),assessment_type=p.assessment_type,body_region=p.body_region,symptoms=p.symptoms,status="submitted",metadata_json={})
 db.add(x);db.commit();db.refresh(x);return {"id":str(x.id),"status":x.status}
@router.get("")
def mine(u=Depends(current_user),db:Session=Depends(db_session)):
 return [{"id":str(x.id),"assessment_type":x.assessment_type,"status":x.status,"created_at":x.created_at.isoformat()} for x in db.query(Assessment).filter(Assessment.patient_id==UUID(u["id"])).order_by(Assessment.created_at.desc()).limit(100)]
@router.get("/{item_id}")
def one(item_id:UUID,u=Depends(current_user),db:Session=Depends(db_session)):
 x=db.query(Assessment).filter(Assessment.id==item_id,Assessment.patient_id==UUID(u["id"])).first()
 if not x:raise HTTPException(404,"Assessment not found")
 return {"id":str(x.id),"assessment_type":x.assessment_type,"symptoms":x.symptoms,"status":x.status}
