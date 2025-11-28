from pydantic import BaseModel



class AppSchema(BaseModel):
    status_code: int 
    developer: str 
    ping: str 

class PostUserSchema(BaseModel):
    status_code: int
    token: str 
    balance: int | float 
    
class DeleteUserSchema(BaseModel):
    status_code: int
    message: str 
    