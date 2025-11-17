from fastapi import APIRouter
router = APIRouter(prefix="/moderate", tags=["Moderation"])

@router.get("/queue")
def get_queue():
    return {"queue": []}
