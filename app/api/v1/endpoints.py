from fastapi import APIRouter, HTTPException, Depends
from app.models.chat import ChatCompletionRequest, ChatCompletionResponse
from app.services.router import RouterService

router = APIRouter()

# Dependency Injection for RouterService
def get_router_service():
    return RouterService()

@router.post("/chat/completions", response_model=ChatCompletionResponse, tags=["Inference"])
async def chat_completions(
    request: ChatCompletionRequest,
    service: RouterService = Depends(get_router_service)
):
    """
    Unified endpoint for chat completions.
    Routes to the best provider based on policy, checks cache, and handles failover.
    """
    try:
        response = await service.route_request(request)
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Gateway Error")
