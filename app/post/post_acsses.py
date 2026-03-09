
from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from uuid import UUID
from app.post.post_validator import PostCreate,PostUpdate
from app.auth.jwt.security import auth
from app.model.models import Post
from app.follow.follower_acsses import FollowServices

from logs.logs_uttils import get_logger
logger=get_logger("post acsses")
class PostService:
    """
    Service class for post 
    Handal row database opretions such as:
    -Create
    

    """
    @classmethod
    def create_post(
        cls,
        db:Session,
        user_id:UUID,
        modelCreate:PostCreate
        )->Post:
        logger.info("create post")
        """
        Create new Post record. 

        Args:
         db(Session):Activate database session ,
         user_id(str): Used as Forien key
         modelCreate(PostCreate):Validated input payload

        Returns:
         Post: Newly created Post instance

        """
        postObj=Post(
            title=modelCreate.title,
            desc=modelCreate.desc,
            user_id=user_id
        )
        
        db.add(postObj)
        logger.info("Post is created and added in db ")
        db.commit()
        db.refresh(postObj)
        return postObj


    # def get_posts(self,db:Session,user_id:int):
    #     return db.query(Post).filter(user_id==Post.user_id,
    #                                  Post.is_deleted==False).all()
    
    # def get_post(self,db:Session,user_id:int,post_id):
    #     return db.query(Post).filter(user_id==Post.user_id,
    #                                 post_id==Post.post_id,
    #                                 Post.is_deleted==False).frist()
    
    
    @classmethod
    def get_all_follower_post(cls, db:Session,current_user_id:UUID):
        follower_list=FollowServices.get_Followers(db,current_user_id)

        post_list=[]
        for follower in follower_list:
            p_user_id=follower.follower_id
            posts=db.query(Post).filter(p_user_id==Post.user_id).all()
            post_list.append(posts)

        return post_list
        
        
   