from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.auth import current_user
from app.routers import assessments,ai,appointments,chatbot,uploads,reports,admin
app=FastAPI(title=settings.app_name,version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.cors_origins.split(",")],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
@app.get("/health")
def health():return {"status":"ok"}
@app.get("/api/v1/auth/me")
def me(u=Depends(current_user)):return {"id":u["id"],"email":u["email"]}
for r in [assessments.router,ai.router,appointments.router,chatbot.router,uploads.router,reports.router,admin.router]:app.include_router(r)
