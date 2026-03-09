from pydantic import Field,BaseModel

class PostCreate(BaseModel):
    title:str
    desc:str
    

class PostUpdate(BaseModel):
    title:str=Field(None, min_length=10)
    desc:str=Field(None,min_length=50, max_length=300)

