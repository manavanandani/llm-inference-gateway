from app.utils.metrics import LLM_PROVIDER_LATENCY, TOKEN_USAGE
import time
import structlog

logger = structlog.get_logger()

class RouterService:
    def __init__(self):
        self.providers: dict[str, BaseProvider] = {
            "mock": MockProvider(),
            # Future: "openai": OpenAIProvider(), "anthropic": AnthropicProvider()
        }
        self.cache_service = CacheService()

    async def route_request(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        """
        Intelligent routing logic:
        1. Check Cache
        2. Select Provider
        3. Execute Request
        4. Cache Result (if successful)
        """
        
        # 1. Check Cache
        cached_response = await self.cache_service.get_cached_response(request)
        if cached_response:
            logger.info("cache_hit", model=request.model, response_id=cached_response.id)
            return cached_response

        # 2. Select Provider (Simple logic for now: always use Mock unless configured)
        provider_key = "mock"
        provider = self.providers.get(provider_key)
        
        if not provider:
            raise ValueError(f"No provider available for model {request.model}")

        # 3. Execute Request
        start_time = time.time()
        try:
            response = await provider.chat_completion(request)
            duration = time.time() - start_time
            
            # Record Metrics
            LLM_PROVIDER_LATENCY.labels(provider=provider_key, model=request.model).observe(duration)
            TOKEN_USAGE.labels(model=request.model, type="prompt").inc(response.usage.prompt_tokens)
            TOKEN_USAGE.labels(model=request.model, type="completion").inc(response.usage.completion_tokens)

            logger.info("provider_success", provider=provider_key, duration_ms=round(duration * 1000, 2))
        except Exception as e:
            logger.error("provider_failure", provider=provider_key, error=str(e))
            raise e

        # 4. Cache Result
        await self.cache_service.set_cached_response(request, response)
        
        return response

import time
