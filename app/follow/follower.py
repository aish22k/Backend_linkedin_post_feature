from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.user.helper import get_current_user
from app.follow.follower_acsses import FollowServices
from app.model.models import User,Follower
from logs.logs_uttils import get_logger
logger=get_logger("follower-router")
class FollowerRouter:
    def __init__(self):
        self.router=APIRouter(
            prefix="/follow",
            tags=['Follow']
        )
        
        self.router.post("/users/{user_id}/")(self.follow_users)
        self.router.get("/users/{user_id}/")(self.list_followers)

    async def follow_users(self ,user_id,
                     db:Session=Depends(get_db),
                     current_user:User=Depends(get_current_user)):
        try:
            
            obj=FollowServices.follow_user( db=db,
                                           current_user_id=current_user.user_id,
                                           target_user_id=user_id)
            logger.info("follow  is  completed")

            return {"result":"follow sucssesful"}
        except:
            logger.error("user not found")
            raise HTTPException(status_code=404,detail="not found")
        
    async def list_followers(
        self,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
        ):
        followers = FollowServices.get_Followers(
            db=db,
            current_user_id=current_user.user_id
        )
        logger.info("follwer list fetched")
        return followers
        
followRouter=FollowerRouter()