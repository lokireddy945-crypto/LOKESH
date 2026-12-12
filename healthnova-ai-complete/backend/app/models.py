import uuid
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import String,Text,DateTime,func
from sqlalchemy.dialects.postgresql import UUID,JSONB
class Base(DeclarativeBase):pass
class Assessment(Base):
 __tablename__="assessments"
 id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
 patient_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),nullable=False,index=True)
 assessment_type:Mapped[str]=mapped_column(String(40))
 body_region:Mapped[str|None]=mapped_column(String(80))
 symptoms:Mapped[str|None]=mapped_column(Text)
 status:Mapped[str]=mapped_column(String(30),default="submitted")
 metadata_json:Mapped[dict]=mapped_column("metadata",JSONB,default=dict)
 created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now())
