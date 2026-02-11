"""Data models for the voice assistant."""
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional


class Intent(BaseModel):
    """Enhanced intent schema with action support."""
    intent: str = Field(
        ..., 
        pattern="^(open_app|open_website|browser_action|search|play_video|send_email|system_control|exit|unknown)$"
    )
    target: str = Field(default="")
    action: str = Field(default="")
    parameters: Dict[str, Any] = Field(default_factory=dict)
    confidence: str = Field(..., pattern="^(high|medium|low)$")
    
    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "intent": "play_video",
                "target": "youtube",
                "action": "play_lofi",
                "parameters": {"query": "lofi hip hop radio"},
                "confidence": "high"
            }
        }
