from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import Optional
from datetime import datetime
import re
from uuid import UUID

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class UserCreate(BaseModel):
    name:str
    email:str
    bio:str
    age:int
    gender:str
    password:str

class UserUpdate(BaseModel):
    name:Optional[str]=Field(None, min_length=3, max_length=30)
    email:Optional[EmailStr]=Field(None)
    bio:Optional[str]=Field(None, min_length=20, max_length=200)
    age:Optional[int]=Field(None )
    gender:Optional[str]=Field(None)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if value is None:
            return value
        
        value = value.strip()
        if not re.match(r"^[A-Za-z ]+$", value):
            raise ValueError("Name must contain only alphabets and spaces")

        return value
        
        
   

class UserResponse(BaseModel):
    user_id:UUID
    name:str
    email:str
    bio:str
    age:int
    gender:str
    updated_at:datetime 
    created_at:datetime

    class config:
        from_attributes=True