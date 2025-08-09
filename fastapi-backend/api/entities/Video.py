from sqlalchemy import Column, String, Integer, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from database.core import Base

class Video(Base):
    __tablename__ = 'videos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    url = Column(String(255), nullable=False)
    duration = Column(Integer)  # duration in seconds
    order = Column(Integer) 
    section_id = Column(Integer, ForeignKey('sections.id'), nullable=False)
    course = relationship("Course", back_populates='videos')    # order of the video in the course
    section = relationship("Section", back_populates="videos")
    created_at = Column(DateTime, default=datetime.now) 