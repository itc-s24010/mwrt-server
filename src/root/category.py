from fastapi import APIRouter
from fastapi.responses import JSONResponse
from fastapi import status
from pydantic import BaseModel

from _db import db



router = APIRouter()





@router.get("/category")
async def getCategories():
    try:
        if not db.is_connected():
            await db.connect()
        categories = await db.category.find_many(
            include={
                "tasks": False
            }
        )
        return categories

    except Exception as e:
        return JSONResponse(content={"error": f"Failed to fetch categories: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





class Req_addCategory(BaseModel):
    name: str

@router.post("/category")
async def addCategory(req: Req_addCategory):
    try:
        if not db.is_connected():
            await db.connect()
        new_category = await db.category.create(
            data={
                "name": req.name
            }
        )
        return new_category
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to add category: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


