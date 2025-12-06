from pydantic import BaseModel, EmailStr

class UserCredentials(BaseModel):
    email: EmailStr
    password: str

class User(UserCredentials):
    id: int

class Token(BaseModel):
    access_token: str
    token_type: str
