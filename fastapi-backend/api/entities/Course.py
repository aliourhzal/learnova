from sqlalchemy import Column, String, DECIMAL, Text, DateTime, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from database.core import Base

class Course(Base):
  __tablename__ = 'courses'

  id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)
  title = Column(String(255), nullable=False)
  description = Column(Text, nullable=False)
  price = Column(DECIMAL(10, 2), nullable=False)
  rating = Column(DECIMAL(2, 1), default=0)
  num_enrolled = Column(Integer, default=0)
  published = Column(Boolean, nullable=False)
  thumbnail = Column(String(36))
  instructor_id = Column(String(36), ForeignKey('users.id'), nullable=False)
  category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
  category = relationship("Category", back_populates="courses")
  videos = relationship("Video", back_populates="course", cascade="all, delete-orphan")
  students = relationship(
    "User",
    secondary="enrollments",
    back_populates="enrolled_courses"
  )
  instructor = relationship("User", back_populates="courses")
  comments = relationship("Comment", back_populates="course", cascade="all, delete-orphan")
  sections = relationship("Section", back_populates="course", cascade="all, delete-orphan")
  created_at = Column(DateTime, default=datetime.now(timezone.utc))
  updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
