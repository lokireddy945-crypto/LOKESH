from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
 app_name:str="HealthNova AI API";app_env:str="development";cors_origins:str="http://localhost:5173";database_url:str="";supabase_jwt_secret:str="";supabase_jwks_url:str=""
 model_config=SettingsConfigDict(env_file=".env",extra="ignore")
settings=Settings()
