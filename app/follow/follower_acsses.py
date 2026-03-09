from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.model.models import User,Follower
from uuid import UUID
from logs.logs_uttils import get_logger
logger=get_logger("follow services")

class FollowServices:
    @classmethod
    def follow_user(cls,db:Session,current_user_id:UUID,target_user_id:UUID):

        exist=db.query(User).filter( User.user_id == target_user_id).first()

        if not exist:
            logger.warning("following  user which not exist")
            raise HTTPException(status_code=404,detail="User not found")
        
        already_following = db.query(Follower).filter(
            Follower.follower_id == current_user_id,
            Follower.following_id == target_user_id
            ).first()

        if already_following:
            logger.info("ulredy followed to this user")
            raise HTTPException(
                status_code=400,
                detail="You are already following this user"
            )


        if str(target_user_id) == str(current_user_id):
            logger.error("user follow thier self")
            raise HTTPException(
                status_code=400,
                detail="You can't follow yourself"
            )
        
        obj=Follower(
            follower_id=current_user_id,
            following_id=target_user_id
        )
        
        db.add(obj)
        logger.info("following is commpleted")
        db.commit()
        db.refresh(obj)

        return obj
    
    @classmethod
    def get_Followers(cls, db:Session, current_user_id:UUID):

        follower_list=db.query(Follower).filter(current_user_id==Follower.follower_id).all()
        logger.info("folloer list is fetched ")
        return follower_list