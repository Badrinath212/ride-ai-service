from fastapi import APIRouter
from app.services.analytics_service import AnalyticsService
from app.models.analytics_request import Analytics_Request

router = APIRouter(
    prefix="/analytics",
    tags=["analytics"]
)

analytics_service = AnalyticsService()

@router.post("/chat")
def analytics_chat(analytics_request: Analytics_Request):
    print(f"Received question: {analytics_request.question}")

    response = analytics_service.process_question(analytics_request.question)
    return {"response": response}