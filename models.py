from sqlalchemy import Column,Integer,String,Boolean
from database import Base

class to_do(Base):
    __tablename__ = "TODOS"
    
    id = Column(Integer,primary_key=True,index = True)
    title = Column(String,nullable=False)
    description = Column(String)
    completed = Column(Boolean,default=False)
    
    