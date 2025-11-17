from fastapi import APIRouter
router = APIRouter(prefix="/contribute", tags=["Contributions"])

@router.post("/use")
def submit_use():
    return {"message": "Use submitted"}
