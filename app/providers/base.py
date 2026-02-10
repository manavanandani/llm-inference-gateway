from abc import ABC, abstractmethod
from app.models.chat import ChatCompletionRequest, ChatCompletionResponse

class BaseProvider(ABC):
    """
    Abstract Base Class for LLM Providers.
    Any new provider (OpenAI, Anthropic, Llama) must implement this interface.
    """
    
    @abstractmethod
    async def chat_completion(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        """
        Execute a chat completion request against the provider.
        """
        pass
    
    @abstractmethod
    def health_check(self) -> bool:
        """
        Check if the provider is healthy/reachable.
        """
        pass
