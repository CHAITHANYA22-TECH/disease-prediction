from fastapi import APIRouter

router = APIRouter(prefix="/trend-analysis", tags=["Trend Analysis"])

@router.get("/")
def trend_analysis():
    return {
        "trend": "Cases rise during monsoon season in India"
    }
