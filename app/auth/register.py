from fastapi import Depends, HTTPException,APIRouter
from sqlalchemy.orm import Session
from app.model.models import User

from app.database.session import get_db
from app.user.user_acsses import UserService
from app.user.user_validator import UserCreate,UserResponse

router=APIRouter(prefix="/register", tags=["Register"])
@router.post("/",response_model=UserResponse)
async def register_user(
        model:UserCreate,
        db:Session=Depends(get_db)
    ):
        # try:
            print ("++++++++++Hii+++++++++++++++++++++++")
            obj=UserService.create_user(
                db=db,
                modelCreate=model 
            )
            print("========================")
            print(obj)
            return obj

        # except:
        #     raise HTTPException(status_code=401,detail="conflict")
    