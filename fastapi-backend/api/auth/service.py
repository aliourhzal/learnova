import os
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from jose import jwt, JWTError
from datetime import datetime, timezone, timedelta

from .model import RegisterUserRequest
from entities.User import User

load_dotenv()

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="api/v1/auth/token");
bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

JWT_SECRET = os.getenv('JWT_SECRET')
ALGORITHM = os.getenv('ALGORITHM')

def generate_jwt_token(email: str, id: str):
  payload = {
    "sub": email,
    "id": id,
    "exp": datetime.now(timezone.utc) + timedelta(hours=10)
  }
  
  return jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)

def verify_password(password: str, hash: str):
  return bcrypt_context.verify(password, hash)

def get_password_hash(password: str):
  return bcrypt_context.hash(password)

def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
  try:
    payload = jwt.decode(token, JWT_SECRET, algorithm=ALGORITHM)
    email = payload.get('sub')
    id = payload.get('id')

    if not email or not id:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="could not validate user")
    return ({
      "id": id,
      "email": email
    })

  except JWTError:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="could not validate user")
  
user_dependency = Annotated[dict, Depends(get_current_user)]

def register_user(db: Session, user_data: RegisterUserRequest):
  try:
    user_model = User(
      firstname = user_data.firstname,
      lastname = user_data.lastname,
      username = user_data.username,
      email = user_data.email,
      role = user_data.role,
      hashed_password = get_password_hash(user_data.password)
    )

    db.add(user_model)
    db.commit()
  except IntegrityError as e:
    db.rollback()
    error_code = e.orig.args[0]
    error_message: str = e.orig.args[1]
    if ( error_code == 1062 and 'email' in error_message ):
      raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
    elif ( error_code == 1062 and 'username' in error_message ):
      raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")
    else:
      raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not register user")
  except Exception as e:
      raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not register user")

def login_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session):
  try:
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    
    authenticated = verify_password(form_data.password, user.hashed_password)
    if not authenticated:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    token = generate_jwt_token(user.email, user.id)

    return ({
      "access_token": token,
      "token_type": "bearer"
    })

  except:
    raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not login user")