from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    max_mb_per_minute: float = 60
    max_width: int = 1280
    crf: int = 26
    audio_bitrate: str = "128k"