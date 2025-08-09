from fastapi import HTTPException, status
from pydantic import BaseModel, Field, model_validator

class PasswordChangeRequest(BaseModel):
    old_password: str = Field(min=8)
    new_password: str = Field(min=8)
    confirm_password: str = Field(min=8)

    @model_validator(mode='after')
    def validate_passwords(self):
        if self.new_password != self.confirm_password:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Passwords do not match")
        return self