"""Prompt manager for loading and rendering Prompty files."""
import json
import pathlib
from typing import Any, Dict
import prompty
from openai.types.chat import ChatCompletionMessageParam

class PromptManager:
    """Base class for prompt management."""
    
    def load_prompt(self, path: str):
        raise NotImplementedError
    
    def load_tools(self, path: str):
        raise NotImplementedError
    
    def render_prompt(self, prompt, data) -> list[ChatCompletionMessageParam]:
        raise NotImplementedError

class PromptyManager(PromptManager):
    """Manager for Prompty-based prompts."""
    
    PROMPTS_DIRECTORY = pathlib.Path(__file__).parent / "prompts"
    
    def load_prompt(self, path: str):
        """Load a prompty file."""
        return prompty.load(self.PROMPTS_DIRECTORY / path)
    
    def load_tools(self, path: str):
        """Load tools/functions from JSON file."""
        return json.loads(open(self.PROMPTS_DIRECTORY / path).read())
    
    def render_prompt(self, prompt, data: Dict[str, Any]) -> list[ChatCompletionMessageParam]:
        """Render prompt with data, returns messages for OpenAI API."""
        return prompty.prepare(prompt, data)