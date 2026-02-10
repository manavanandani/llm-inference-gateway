import json
import hashlib
from typing import Optional
import redis.asyncio as redis
from app.core.config import settings
from app.models.chat import ChatCompletionRequest, ChatCompletionResponse

class CacheService:
    def __init__(self):
        self.redis = redis.from_url(settings.REDIS_URL, decode_responses=True)
        self.ttl = 3600  # Cache for 1 hour by default

    def _generate_key(self, request: ChatCompletionRequest) -> str:
        # Create a deterministic hash of the request
        # We include model, messages, and critical params
        payload = request.model_dump_json(include={'model', 'messages', 'temperature', 'max_tokens'})
        return f"llm_cache:{hashlib.sha256(payload.encode()).hexdigest()}"

    async def get_cached_response(self, request: ChatCompletionRequest) -> Optional[ChatCompletionResponse]:
        key = self._generate_key(request)
        cached_data = await self.redis.get(key)
        if cached_data:
            return ChatCompletionResponse.model_validate_json(cached_data)
        return None

    async def set_cached_response(self, request: ChatCompletionRequest, response: ChatCompletionResponse):
        key = self._generate_key(request)
        await self.redis.set(key, response.model_dump_json(), ex=self.ttl)
