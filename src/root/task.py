from datetime import datetime
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from fastapi import status
from pydantic import BaseModel

from _db import db



router = APIRouter()





@router.get("/task")
async def getTasks(categoryId: str | None = None, gte: str | None = None, lte: str | None = None):
    try:
        if not db.is_connected():
            await db.connect()
        tasks = await db.task.find_many(
            include={
                "category": True
            }
        )
        return tasks

    except Exception as e:
        return JSONResponse(content={"error": f"Failed to fetch tasks: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)






class Req_queryTasks(BaseModel):
    categoryId: str | None = None
    gte: datetime | None = None
    lte: datetime | None = None


@router.post("/task/query")
async def queryTasks(req: Req_queryTasks):
    try:
        if not db.is_connected():
            await db.connect()
        tasks = await db.task.find_many(
            where={
                "categoryId": {
                    "equals": req.categoryId
                } if req.categoryId else {},

                "scheduledStartAt": {
                    "gte": req.gte,
                    "lte": req.lte
                } if req.gte and req.lte else {
                    "gte": req.gte
                } if req.gte else {
                    "lte": req.lte
                } if req.lte else {}
            },
            include={
                "category": True
            }
        )
        return tasks

    except Exception as e:
        return JSONResponse(content={"error": f"Failed to query tasks: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)






@router.get("/task/{taskId}")
async def getTaskDetail(taskId: str):
    print(taskId)
    try:
        if not db.is_connected():
            await db.connect()
        task = await db.task.find_unique(
            where={
                "id": taskId
            },
            include={
                "category": True,
                "memos": True
            }
        )
        return task if task else JSONResponse(content={"error": "Task not found"}, status_code=status.HTTP_404_NOT_FOUND)

    except Exception as e:
        return JSONResponse(content={"error": f"Failed to fetch task detail: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





class Req_addTask(BaseModel):
    name: str
    scheduledStartAt: datetime
    categoryId: str | None = None


@router.post("/task")
async def addTask(req: Req_addTask):
    try:
        if not db.is_connected():
            await db.connect()
        new_task = await db.task.create(
            data={
                "name": req.name,
                "categoryId": req.categoryId,
                "scheduledStartAt": req.scheduledStartAt
            },
            include={
                "category": True
            }
        )
        return new_task
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to add task: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)






class Req_updateTask(BaseModel):
    name: str | None = None
    scheduledStartAt: datetime | None = None
    categoryId: str | None = None
    startedAt: datetime | None = None
    endedAt: datetime | None = None



@router.put("/task/{taskId}")
async def updateTask(taskId: str, req: Req_updateTask):
    try:
        if not db.is_connected():
            await db.connect()
        updated_task = await db.task.update(
            where={
                "id": taskId
            },
            data={
                **({} if req.name is None else {"name": req.name}),
                **({} if req.scheduledStartAt is None else {"scheduledStartAt": req.scheduledStartAt}),
                **({} if req.startedAt is None else {"startedAt": req.startedAt}),
                **({} if req.endedAt is None else {"endedAt": req.endedAt})
            },
            include={
                "category": True
            }
        )
        return updated_task
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to update task: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)





@router.delete("/task/{taskId}")
async def deleteTask(taskId: str):
    try:
        if not db.is_connected():
            await db.connect()
        await db.task.delete(
            where={
                "id": taskId
            }
        )
        return JSONResponse(content={"message": "Task deleted successfully"}, status_code=status.HTTP_200_OK)
    except Exception as e:
        return JSONResponse(content={"error": f"Failed to delete task: {e}"}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)