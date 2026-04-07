import os
from typing import Optional

class Config:
    def __init__(self):
        self.api_key: Optional[str] = os.getenv('OPENAI_API_KEY')
        self.model: str = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        self.max_tokens: int = int(os.getenv('MAX_TOKENS', '1000'))
        self.temperature: float = float(os.getenv('TEMPERATURE', '0.7'))
        
    def validate(self) -> bool:
        return self.api_key is not None and len(self.api_key.strip()) > 0

config = Config()