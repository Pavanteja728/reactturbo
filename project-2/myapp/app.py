# app.py
from tg import TGController, expose, redirect, AppConfig
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base

DATABASE_URL = "sqlite:///test.db"
engine = create_engine(DATABASE_URL, echo=True)
Session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))

Base.metadata.create_all(engine)


class RootController(TGController):

    @expose('json')
    def people(self):
        session = Session()
        people = session.query(Person).all()
        return [{"id": p.id, "name": p.name} for p in people]

    @expose()
    def add(self, name=None):
        if not name:
            redirect('/')
        session = Session()
        new_person = Person(name=name)
        session.add(new_person)
        session.commit()
        redirect('/')

    @expose()
    def index(self):
        session = Session()
        people = session.query(Person).all()
        html = """
        <h1>People List</h1>
        <ul>
        {}
        </ul>
        <form method="GET" action="/add">
            <input name="name" placeholder="Enter name" required/>
            <button type="submit">Add Person</button>
        </form>
        """.format(''.join(f"<li>{p.name} (id: {p.id})</li>" for p in people))
        return html


config = AppConfig(minimal=True)
config.renderers = ['json']
config.default_renderer = 'json'
config.root_controller = RootController()

app = config.make_wsgi_app()

if __name__ == '__main__':
    from wsgiref.simple_server import make_server
    print("Serving on http://localhost:8080")
    server = make_server('0.0.0.0', 8080, app)
    server.serve_forever()
