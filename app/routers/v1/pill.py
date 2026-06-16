from fastapi import APIRouter, Body

# 127.0.0.1:8000/api/v1/pill/classify

router = APIRouter(prefix="/api/v1/pill", tags=["pill"])


@router.get("/classify")
async def classify_pill():
    try:
        return ({"test": "message"},)
    except Exception as e:
        return {"message": str(e)}
