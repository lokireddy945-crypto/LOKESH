from fastapi import Header,HTTPException
from jose import jwt,JWTError
from app.core.config import settings
async def current_user(authorization:str|None=Header(default=None)):
 if not authorization or not authorization.startswith("Bearer "):raise HTTPException(401,"Bearer token required")
 if not settings.supabase_jwt_secret:raise HTTPException(503,"JWT verification is not configured")
 try: c=jwt.decode(authorization[7:],settings.supabase_jwt_secret,algorithms=["HS256"],options={"verify_aud":False})
 except JWTError:raise HTTPException(401,"Invalid or expired token")
 if not c.get("sub"):raise HTTPException(401,"Token subject missing")
 return {"id":c["sub"],"email":c.get("email"),"claims":c}
