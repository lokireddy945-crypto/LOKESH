from pydantic import BaseModel,Field
from typing import Literal
from datetime import datetime
class AssessmentCreate(BaseModel):
 assessment_type:Literal["skin","hair","body","medical_image"]
 body_region:str|None=None
 symptoms:str|None=Field(default=None,max_length=5000)
class AppointmentCreate(BaseModel):
 doctor_id:str
 starts_at:datetime
 ends_at:datetime
class ChatMessage(BaseModel):
 message:str=Field(min_length=1,max_length=4000)
