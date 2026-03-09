from passlib.context import CryptContext
from jose import jwt,JWTError
from typing import Optional
from datetime import datetime,timedelta
from fastapi  import HTTPException,status
from settings import setting
 
class AuthService:
    """
    """
    def __init__(self):
        self.pwd_context=CryptContext(
            schemes=["bcrypt"],
            deprecated="auto"
        )
  
    def  hash_password(self, password:str )->str:
        """ hash plain password"""
        return  self.pwd_context.hash(password)
    
   
    def verify_password(self,plan_password:str , hash_pass:str):
        """verify plain and hashed password is correct """
        return self.pwd_context.verify(plan_password,hash_pass)
    
    def create_access_tocken(self, subject:str,expires_delta:Optional[timedelta]=None)->str:
        if expires_delta:
            expire=datetime.utcnow() +expires_delta
        else:
            expire=datetime.utcnow()+timedelta(minutes=setting.ACCESS_TOKEN_EXPIRY_MINUTES)
        
        payload={
            "sub":subject,
            "exp":expire
        }
        
        encode_jwt=jwt.encode(
            payload,
            setting.JWT_SECURITY_KEY,
            algorithm=setting.JWT_ALGORITHM
            )
        
        return encode_jwt
    

    def decode_access_token(self, token:str)->str:
        
            payload=jwt.decode(
                token,
                setting.JWT_SECURITY_KEY,
                algorithms=setting.JWT_ALGORITHM
            )
            subject:str=payload.get("sub")
        
            if subject is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZE,
                    detail="Invalid token"
                )
        
            return subject

auth=AuthService()