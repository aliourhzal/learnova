from sqlalchemy import Column, String, Enum, Boolean, DateTime
from sqlalchemy.orm import relationship
import enum
import datetime
import uuid

from database.core import Base

class Role(enum.Enum):
  ADMIN = 'ADMIN'
  STUDENT = 'STUDENT'
  INSTRUCTOR = 'INSTRUCTOR'
  MANAGER = 'MANAGER'

class User(Base):
  __tablename__ = 'users'

  id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
  firstname = Column(String(50), nullable=False)
  lastname = Column(String(50), nullable=False)
  username = Column(String(50), nullable=False, unique=True)
  email = Column(String(254), unique=True, nullable=False)
  role = Column(Enum(Role), nullable=False)
  enabled = Column(Boolean, nullable=False, default=False)
  hashed_password = Column(String(80), nullable=False)
  courses = relationship("Course", back_populates="instructor", cascade="all, delete-orphan")
  enrolled_courses = relationship(
    "Course",
    secondary="enrollments",
    back_populates="students"
  )
  comments = relationship("Comment", back_populates="user", cascade="all, delete-orphan")
  email_verification = relationship("EmailVerification", back_populates="user", cascade="all, delete-orphan")
  created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
