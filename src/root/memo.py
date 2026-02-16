
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from fastapi import status
from pydantic import BaseModel

from _db import db


router = APIRouter()







@router.get("/memo")
async def getMemos(taskId: str | None = None):
    try:
        if not db.is_connected():
            await db.connect()
        memos = await db.memo.find_many(
            where={
                "taskId": taskId
            }
        )
        return memos

    except Exception as e:
        return JSONResponse(content={"error": f"Failed to fetch memos: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





class Req_addMemo(BaseModel):
    content: str
    taskId: str



@router.post("/memo/add")
async def addMemo(req: Req_addMemo):
    try:
        if not db.is_connected():
            await db.connect()
        new_memo = await db.memo.create(
            data={
                "content": req.content,
                "taskId": req.taskId
            }

        )
        return new_memo
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to add memo: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)



class Req_updateMemo(BaseModel):
    content: str

@router.put("/memo/{memoId}")
async def updateMemo(memoId: str, req: Req_updateMemo):
    try:
        if not db.is_connected():
            await db.connect()
        updated_memo = await db.memo.update(
            where={
                "id": memoId
            },
            data={
                "content": req.content
            }
        )
        return updated_memo
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to update memo: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)




@router.delete("/memo/{memoId}")
async def deleteMemo(memoId: str):
    try:
        if not db.is_connected():
            await db.connect()
        await db.memo.delete(
            where={
                "id": memoId
            }
        )
        return JSONResponse(content={"message": "Memo deleted successfully"}, status_code=status.HTTP_200_OK)
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to delete memo: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

