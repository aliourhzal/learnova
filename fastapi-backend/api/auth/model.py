from pydantic import BaseModel, EmailStr, Field, model_validator
from typing_extensions import Self, Literal
from fastapi import status, HTTPException

class RegisterUserRequest(BaseModel):
  firstname: str
  lastname: str
  username: str
  email: EmailStr
  role: Literal['STUDENT', 'INSTRUCTOR']
  password: str = Field(min=8)
  confirm_password: str = Field(min=8)

  @model_validator(mode='after')
  def check_password_mismatch(self) -> Self:
    if self.confirm_password != self.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="passwords do not match")
    return self
  
class Token(BaseModel):
    access_token: str
    token_type: str

