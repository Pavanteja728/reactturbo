from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session

database_url = "sqlite:///test.db"

engine = create_engine(database_url, echo=True)
Session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=True)

Base.metadata.create_all(engine)
