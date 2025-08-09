from sqlalchemy import Integer, Column, String, ForeignKey, DateTime
from datetime import datetime, timezone

from database.core import Base

class Enrollment(Base):
    __tablename__ = 'enrollments'

    user_id = Column(String(36), ForeignKey('users.id'), primary_key=True)
    course_id = Column(Integer, ForeignKey('courses.id'), primary_key=True)
    enrolled_at = Column(DateTime, default=datetime.now(timezone.utc))