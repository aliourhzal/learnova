from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from database.core import Base

class Resource(Base):
    __tablename__ = 'resources'

    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(20), nullable=False)  # e.g., 'image', 'link', 'doc'
    url = Column(Text, nullable=False)
    description = Column(Text)
    section_id = Column(Integer, ForeignKey('sections.id'), nullable=False)

    section = relationship("Section", back_populates="resources")