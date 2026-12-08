
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    # App info
    APP_NAME:str = "GenAI Conversational Assistant"
    APP_VERSION:str = "1.0.0"
    ENVIRONMENT:str = "development"
    APP_DESCRIPTION:str = "GenAI Conversational Assistant"

    #Groq data
    GROQ_API_KEY:SecretStr | None = None 
    GROQ_MODEL:str = "openai/gpt-oss-120b"


    #Pydantic settings configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()