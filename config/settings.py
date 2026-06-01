"""
ARIA Configuration Settings
Loads and validates configuration from environment variables
"""
import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load .env file
env_file = Path(__file__).parent.parent / ".env"
if env_file.exists():
    load_dotenv(env_file)


class Settings(BaseSettings):
    """Application settings from environment variables."""

    # LLM Configuration
    claude_api_key: str = os.getenv("CLAUDE_API_KEY", "")
    claude_model: str = os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    use_ollama_fallback: bool = os.getenv("USE_OLLAMA_FALLBACK", "false").lower() == "true"

    # User Configuration
    user_name: str = os.getenv("USER_NAME", "User")
    user_gender: str = os.getenv("USER_GENDER", "neutral")  # male, female, neutral
    user_voice_preference: str = os.getenv("USER_VOICE_PREFERENCE", "female_calm")
    enable_voice: bool = os.getenv("ENABLE_VOICE", "false").lower() == "true"

    # API Configuration
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    mcp_port: int = int(os.getenv("MCP_PORT", "8001"))
    frontend_url: str = os.getenv("FRONTEND_URL", "http://localhost:3000")

    # Tool Integrations
    enable_whatsapp: bool = os.getenv("ENABLE_WHATSAPP", "false").lower() == "true"
    enable_telegram: bool = os.getenv("ENABLE_TELEGRAM", "false").lower() == "true"
    enable_gmail: bool = os.getenv("ENABLE_GMAIL", "false").lower() == "true"
    enable_calendar: bool = os.getenv("ENABLE_CALENDAR", "false").lower() == "true"
    enable_web_search: bool = os.getenv("ENABLE_WEB_SEARCH", "true").lower() == "true"
    enable_code_execution: bool = os.getenv("ENABLE_CODE_EXECUTION", "false").lower() == "true"

    # Telegram
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")

    # Google API
    google_client_id: str = os.getenv("GOOGLE_CLIENT_ID", "")
    google_client_secret: str = os.getenv("GOOGLE_CLIENT_SECRET", "")

    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    log_dir: str = os.getenv("LOG_DIR", "logs")
    enable_audit_log: bool = os.getenv("ENABLE_AUDIT_LOG", "true").lower() == "true"

    # Memory Configuration
    memory_dir: str = os.getenv("MEMORY_DIR", "memory")
    compression_threshold: int = int(os.getenv("COMPRESSION_THRESHOLD", "500"))
    auto_backup_memory: bool = os.getenv("AUTO_BACKUP_MEMORY", "true").lower() == "true"

    # Reflection Schedule
    reflection_daily_time: str = os.getenv("REFLECTION_DAILY_TIME", "20:00")
    reflection_weekly_day: str = os.getenv("REFLECTION_WEEKLY_DAY", "sunday")
    reflection_weekly_time: str = os.getenv("REFLECTION_WEEKLY_TIME", "10:00")

    # Safety
    approval_required_for: list = ["delete", "send_external", "file_write"]
    privacy_mode: bool = os.getenv("PRIVACY_MODE", "false").lower() == "true"
    max_memory_size_gb: int = int(os.getenv("MAX_MEMORY_SIZE_GB", "1"))

    # Development
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"
    testing: bool = os.getenv("TESTING", "false").lower() == "true"
    allow_skill_creation: bool = os.getenv("ALLOW_SKILL_CREATION", "true").lower() == "true"

    # Computed paths
    @property
    def memory_path(self) -> Path:
        """Get memory directory path."""
        return Path(self.memory_dir).resolve()

    @property
    def log_path(self) -> Path:
        """Get log directory path."""
        return Path(self.log_dir).resolve()

    def validate_settings(self) -> None:
        """Validate critical settings."""
        if not self.claude_api_key and not self.use_ollama_fallback:
            raise ValueError("CLAUDE_API_KEY must be set if not using Ollama fallback")

        if self.user_gender not in ["male", "female", "neutral"]:
            raise ValueError("USER_GENDER must be 'male', 'female', or 'neutral'")

        if self.user_voice_preference not in [
            "male_warm",
            "male_professional",
            "female_calm",
            "female_energetic",
        ]:
            raise ValueError("Invalid USER_VOICE_PREFERENCE")

        # Create directories if they don't exist
        self.memory_path.mkdir(parents=True, exist_ok=True)
        self.log_path.mkdir(parents=True, exist_ok=True)

    class Config:
        """Pydantic config."""

        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

# Validate on load
settings.validate_settings()

__all__ = ["settings"]
