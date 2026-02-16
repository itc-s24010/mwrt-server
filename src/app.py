from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from datetime import datetime

from prisma import Prisma



app = FastAPI()
db = Prisma()


# !!! dbの接続 正常に動作しないため後で修正
@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.connect()
    yield
    await db.disconnect()



@app.exception_handler(RequestValidationError)
async def handler(request:Request, exc:RequestValidationError):
    return JSONResponse(content={}, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)



# !!! CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*",
        "http://localhost:3000",
        "http://172.16.42.22:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




from root import category, memo, task



app.include_router(category.router)
app.include_router(memo.router)
app.include_router(task.router)




































if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
