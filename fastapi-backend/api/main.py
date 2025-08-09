from fastapi import FastAPI, APIRouter
from auth import controller as AuthController
from database.core import Base, engine
from entities import Category, Comment, Course, EmailVerification, Enrollment, Resource, Section, User, Video

Base.metadata.create_all(bind=engine)

app = FastAPI()
api_router = APIRouter(prefix="/api/v1")
api_router.include_router(AuthController.router)

app.include_router(api_router)