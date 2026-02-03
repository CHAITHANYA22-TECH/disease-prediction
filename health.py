from fastapi import APIRouter

router = APIRouter(prefix="/health-status", tags=["Health"])

@router.get("/")
def health_check():
    return {"status": "Backend running successfully"}
