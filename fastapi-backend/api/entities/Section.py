from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship

from database.core import Base

class Section(Base):
    __tablename__ = 'sections'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    order = Column(Integer)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)

    course = relationship("Course", back_populates="sections")
    videos = relationship("Video", back_populates="section", cascade="all, delete-orphan")
    resources = relationship("Resource", back_populates="section", cascade="all, delete-orphan")