from fastapi import APIRouter

from auth.service import user_dependency
from database.core import db_dependency
from .service import get_user_by_id, change_user_password
from .model import PasswordChangeRequest

router = APIRouter(
  prefix='/users',
  tags=['users']
)

@router.get('/')
def get_user(db: db_dependency, user: user_dependency):
  return get_user_by_id(db, user['id'])

@router.put('/')
def create_user(db: db_dependency, user: user_dependency, new_password: PasswordChangeRequest):
  return change_user_password(db, user['id'], new_password.new_password, new_password.current_password)
  