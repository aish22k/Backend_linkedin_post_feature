from fastapi import FastAPI

from logs.logs_uttils import get_logger
from app.database.session import engine
from app.database.base import Base
from app.post.post import postRouter
from app.user.user import userRouter
from app.auth import login,register
from app.follow.follower import followRouter
from app.notification import notification
from fastapi.middleware.cors import CORSMiddleware
Base.metadata.create_all(bind=engine)

app=FastAPI()
logger=get_logger("main")

origins=["http://localhost:3000",]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],   
    allow_headers=["*"],
)

app.include_router(register.router)
app.include_router(login.router)
app.include_router(userRouter.router)
app.include_router(followRouter.router)
app.include_router(postRouter.router)

@app.get("/")
def hello():
    logger.info("get endpoint fom main.py")
    return "hello from linkedin post"
