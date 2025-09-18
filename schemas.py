from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class usercreate(BaseModel):
    username:str
    email:str
    password:str

class userlogin(BaseModel):
    username:str
    password:str

class userResponse(BaseModel):
    id:int
    username:str
    email:str
    created_at:datetime
    class config:
        from_attributes = True

class Notecreate(BaseModel):
    id:int
    title:str
    content: Optional[str]
    created_at:datetime

    class config:
        from_attributes = True