from sqlalchemy import Column, Integer, String, Float, JSON
from database import Base

class DBMap(Base):
    __tablename__ = 'maps'


    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    created_at = Column(String, nullable=False)
    source = Column(String, nullable=False)
    frame = Column(String, nullable=False)

    resolution = Column(Float, nullable=False)
    width = Column(Integer, nullable=False)
    height = Column(Integer, nullable=False)

    origin_x = Column(Float, nullable=False)
    origin_y = Column(Float, nullable=False)
    origin_yaw = Column(Float, nullable=False)

    data = Column(JSON, nullable=False)