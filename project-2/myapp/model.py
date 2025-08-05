# from sqlalchemy import Column, Integer, String, create_engine
# from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session

# Base = declarative_base()

# class User(Base):
#     __tablename__ = 'users'
#     id = Column(Integer, primary_key=True)
#     name = Column(String(50))

# engine = create_engine('sqlite:///:memory:')
# Session = scoped_session(sessionmaker(bind=engine))
# Base.metadata.create_all(engine)

# # Seed with one user
# session = Session()
# session.add(User(name="Pavan"))
# session.commit()
