from pydantic import BaseModel, EmailStr, ConfigDict

class SignupIn(BaseModel):
    email: EmailStr
    password: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"



class UserOut(BaseModel):
    id: int
    email: str
    model_config = ConfigDict(from_attributes=True)