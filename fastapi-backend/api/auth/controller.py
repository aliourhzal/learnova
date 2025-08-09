from fastapi import APIRouter, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated

from database.core import db_dependency
from .model import RegisterUserRequest, Token
from .service import register_user, login_user

router = APIRouter(
  prefix='/auth',
  tags=['auth']
)

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_user(db: db_dependency, user_data: RegisterUserRequest):
  return register_user(db, user_data)

@router.post('/token', response_model=Token)
def authenticate_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
  return login_user(form_data, db);