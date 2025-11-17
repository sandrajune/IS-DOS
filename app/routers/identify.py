from fastapi import APIRouter, File, UploadFile
router = APIRouter(prefix="/identify", tags=["Identification"])

@router.post("/")
def identify(file: UploadFile = File(...)):
    return {"message": "Image received"}
