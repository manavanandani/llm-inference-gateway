import time
import uuid
import random
import asyncio
from app.providers.base import BaseProvider
from app.models.chat import ChatCompletionRequest, ChatCompletionResponse, Choice, ChatMessage, Usage

class MockProvider(BaseProvider):
    """
    A Mock Provider that simulates latency and generates dummy responses.
    Useful for testing routing, caching, and rate limiting without incurring costs.
    """
    
    async def chat_completion(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        # Simulate network latency (200ms - 800ms)
        await asyncio.sleep(random.uniform(0.2, 0.8))
        
        # Simulate varied token usage based on input length
        prompt_tokens = sum(len(m.content.split()) for m in request.messages)
        completion_tokens = random.randint(20, 100)
        
        # Determine strict or random mock response
        mock_content = f"This is a mock response from {request.model}. I received your message: '{request.messages[-1].content[:20]}...'"
        
        return ChatCompletionResponse(
            id=f"chatcmpl-{uuid.uuid4()}",
            created=int(time.time()),
            model=request.model,
            choices=[
                Choice(
                    index=0,
                    message=ChatMessage(role="assistant", content=mock_content),
                    finish_reason="stop"
                )
            ],
            usage=Usage(
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=prompt_tokens + completion_tokens
            )
        )

    def health_check(self) -> bool:
        return True
