from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.orm import Session

from app.user.user_acsses import UserService
from app.user.user_validator import(UserResponse, UserUpdate)
from app.user.helper import get_current_user
from app.model.models import User
from app.database.session import get_db
from logs.logs_uttils import get_logger
logger=get_logger("user router")

class UserRouter:
    def __init__(self):
        self.router=APIRouter(
            prefix="/user",
            tags=['User']
        )
        
        self.router.get("/get_user",response_model=UserResponse)(self.get_user)
        self.router.get("/get_all_User")(self.get_all_users)
        self.router.patch("/update_user")(self.update_user)
        self.router.delete("/delete_user",response_model=UserResponse)(self.delete_user)
    
    
    async def get_user(
        self,
        current_user:User=Depends(get_current_user)
    ):
        logger.info("get current user")
        try:
            if current_user:
                logger.info(" curent user exist")
                return current_user
            
        except:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User Model not found" 
            )
    
    async def get_all_users(
        self,
        db:Session=Depends(get_db)
    ):
        logger.error("list all user ")
        try:
            all_users=UserService.get_all_user(db=db)
            logger.info("all user fetched")
            return all_users
        
        except:
            logger.error("user are not found")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Users not found" 
            )
    
    async def update_user(
        self,
        model:UserUpdate, 
        current_user:User=Depends(get_current_user),
        db:Session=Depends(get_db)
    ):
        logger.info("user updation end point")
        try:
            obj=UserService.update_user(
                db=db,
                user_id=current_user.user_id,
                modelUpdate=model,
            )
            logger.info("user updated ")
            return obj
        except:
            logger.error(" no updation ")
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                detail="User Model not found" )
        
    async def delete_user(
            self,
            current_user:User=Depends(get_current_user),
            db:Session=Depends(get_db)
    ):
        logger.info("deleting user")
        try: 
            obj=UserService.delete_user(
                db=db,
                user_id=current_user.user_id
            )
            return obj
        except:
             logger.error("error in deleting deleted")
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                 detail="User Model not found" )
        
userRouter=UserRouter()