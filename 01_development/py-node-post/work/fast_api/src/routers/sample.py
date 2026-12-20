from fastapi import APIRouter

router = APIRouter(prefix="/sample", tags=["sample"])

@router.get("/")
def read_root():
    return {"Hello": "World"}