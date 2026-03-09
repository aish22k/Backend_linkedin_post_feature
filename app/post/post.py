from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from uuid import UUID

from app.post.post_acsses import PostService
from app.post.post_validator import( PostCreate, PostUpdate)
from app.user.helper import get_current_user
from app.model.models import Post,User
from app.database.session import get_db
from logs.logs_uttils import get_logger
logger =get_logger("post-router")
class PostRouter:
    
    def __init__(self):
        self.router=APIRouter(
            prefix="/Post",
            tags=['Post']
        )
        self.router.post("/")(self.create_post)
        self.router.get("/")(self.get_all_followers_post)
    
    async def create_post(
        self,
        model:PostCreate,
        db:Session=Depends(get_db),
        current_user:User=Depends(get_current_user)
    ):
        
        try:
            obj=PostService.create_post(
                db=db,
                user_id=current_user.user_id,
                modelCreate=model  
            )
            logger.info("post id created")
            return obj

        except:
            logger.error("post is not able to create")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="problem with createing post")
        
    async def get_all_followers_post(self, 
                                     current_user:User=Depends(get_current_user),
                                     db:Session=Depends(get_db)):

        all_posts=PostService.get_all_follower_post(db=db,current_user_id=current_user.user_id)
        return all_posts
    
    # async def get_post(
    #     self,
    #     current_user:User=Depends(get_current_user),
    #     db:Session=Depends(get_db),
    # ):
    #     try:
    #         obj=PostService.get_post_by_id()
            
    #     except:
    #         raise HTTPException(
    #             status_code=status.HTTP_404_NOT_FOUND,
    #             detail="User Model not found" 
    #         )
    
        
    # async def update_post(
    #     self,
    #     model:PostUpdate, 
    #     current_user:User=Depends(get_current_user),
    #     db:Session=Depends(get_db)
    # ):
    #     try:
    #         obj=PostService.update_user(
    #             modelUpdate=model,
    #             id=current_user.user_id,
    #             db=db
    #         )
    #         return obj
    #     except:
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #             detail="User Model not found" )
        
    # async def delete_post(
    #         self,
    #         current_user:User=Depends(get_current_user),
    #         db:Session=Depends(get_db)
    # ):
    #     try: 
    #         obj=PostService.delete_user(
    #             id=current_user.user_id,
    #             db=db
    #         )
    #         return obj
    #     except:
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #             detail="User Model not found" )
        

postRouter=PostRouter()