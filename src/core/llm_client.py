import openai
from typing import List, Dict, Any, Optional
from .config import config

class LLMClient:
    def __init__(self):
        if not config.validate():
            raise ValueError("OpenAI API key is required")
        openai.api_key = config.api_key
        
    def generate_response(self, messages: List[Dict[str, str]], 
                         max_tokens: Optional[int] = None,
                         temperature: Optional[float] = None) -> str:
        try:
            response = openai.ChatCompletion.create(
                model=config.model,
                messages=messages,
                max_tokens=max_tokens or config.max_tokens,
                temperature=temperature or config.temperature
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise RuntimeError(f"Failed to generate response: {str(e)}")
            
    def generate_simple_response(self, prompt: str) -> str:
        messages = [{"role": "user", "content": prompt}]
        return self.generate_response(messages)