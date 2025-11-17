from fastapi import APIRouter
router = APIRouter(prefix="/plants", tags=["Plants"])

@router.get("/")
def get_plants():
    return {"message": "List of plants"}