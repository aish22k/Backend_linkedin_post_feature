from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from app.auth.jwt.security import auth
from app.user.user_acsses import UserService
from app.database.session import get_db

bearer=HTTPBearer()
def get_current_user(
    creden:HTTPAuthorizationCredentials= Depends(bearer),
    db: Session = Depends(get_db),
):
    token=creden.credentials
    email=auth.decode_access_token(token)
    
    model=UserService.get_user_by_email(db,email)
    
    if not model:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid User")

    return model
  
    