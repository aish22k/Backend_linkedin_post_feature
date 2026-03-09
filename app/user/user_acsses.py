from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from uuid import UUID
from app.user.user_validator import UserCreate,UserUpdate
from app.auth.jwt.security import auth
from app.model.models import User
from logs.logs_uttils import get_logger
logger=get_logger("user_acesses")
class UserService:
    """
    Service class for user 
    Handal row database opretions such as:
    -Create
    -Update
    -List
    -Soft delete

    """
    @classmethod
    def get_user_by_email(cls,db:Session,email:str):
        user=db.query(User).filter(email==User.email,
                                     User.is_deleted==False).first()
        logger.info("user  feched  uding email ID")
        return user
    
    
    @classmethod
    def create_user(
        cls,
        db:Session,
        modelCreate:UserCreate
        )->User:
        logger.info("creating new user")
        """
        Create new user record.
        Performs uniqueness on the provided(id and name) befor insertion. 

        Args:
         db(Session):Activate database session ,
         model(UserRegester):Validated input payload

        Returns:
         User: Newly created User instance

        Raises:
         HTTPException:If user alredy exist

        """
        existing=db.query(User).filter(modelCreate.email==User.email,
                                     User.is_deleted==False).first()
        
        if existing:
            logger.error("user alredy exist")
            raise HTTPException(status_code=409,detail="User alredy Exist")
       
        passw = modelCreate.password
        password_hash=auth.hash_password(passw)
        logger.info("hashed password completed")
        userObj=User(
            name=modelCreate.name,
            email=modelCreate.email,
            bio=modelCreate.bio,
            age=modelCreate.age,
            gender=modelCreate.gender,
            hash_pass=password_hash
        )
       
        db.add(userObj)
        db.commit()
        db.refresh(userObj)
        logger.info("data is added")
        return userObj


    
    @classmethod
    def get_user_by_id(cls,db:Session,user_id:UUID):
        return db.query(User).filter(user_id==User.user_id,
                                     User.is_deleted==False).first()
    
    @classmethod
    def get_all_user(self, db:Session):
        all_user=db.query(User).all()
        return all_user
    
    
    @classmethod
    def update_user(
        cls,
        db:Session,
        user_id:UUID,
        modelUpdate=UserUpdate):
        logger.info("updating data uing patch")
        """
        Update an existing User model.
        Supports partial updates using PATCH-style payload.

        Args:
            db(Session):Activate database session ,
            id(UUID):User model identifier ,
            model(UserUpdate):Validate input payload

        Returns:
            User:User Updated model instance

        Raises:
            HTTPException: If model does not exist

        """
        model = db.query(User).filter(
            User.user_id == user_id,
            User.is_deleted == False
        ).first()
        logger.info("data is fetched")

        if not model:
            logger.error("user not exist")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User Model not found"            )
        
        data= modelUpdate.model_dump(exclude_unset=True)

        for key,value in data.items():
            setattr(model,key,value)

        logger.info("Data is updated ")
        db.commit()
        db.refresh(model)
        return model
    
   

    @classmethod
    def delete_user(
        cls,
        db:Session, 
        user_id:UUID):
        """
        Soft delete a user model.
        Marks the model as deleted without removing it from the database.

        Args:
            db (Session): Active database session
            id (UUID): User model identifier
            
        Raises:
            HTTPException: If model does not exist
        """
        model = db.query(User).filter(
            User.user_id == user_id,
            User.is_deleted == False
        ).first()

        if not model:
            logger.error("model Not exist to delete ")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User model not found"
            )
        
        model.is_deleted = True
        logger.info("soft delete is done ")
        db.commit()
        return model
        



    