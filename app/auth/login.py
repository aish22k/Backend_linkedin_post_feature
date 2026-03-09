from fastapi import Depends, HTTPException,APIRouter,status
from sqlalchemy.orm import Session

from app.model.models import User
from app.database.session import get_db
from app.user.user_acsses import UserService
from app.user.user_validator import UserLogin
from app.auth.jwt.security import auth
router=APIRouter(prefix="/login", tags=["Login"])

@router.post("/")
def login(model:UserLogin,db:Session=Depends(get_db)):
    check_user=db.query(User).filter(model.email==User.email,
                                     User.is_deleted==False).first()

    if not check_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="user email is Invalid")
    
    if not auth.verify_password(model.password,check_user.hash_pass):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Password")
    
    token=auth.create_access_tocken(model.email)

    return{
        "token":token,
        "result": "login Succesful" 
    }
