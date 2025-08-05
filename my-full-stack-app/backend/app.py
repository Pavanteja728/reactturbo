from tg import TGController, expose, AppConfig, response
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base

# === Database Setup ===
DATABASE_URL = "sqlite:///test.db"
engine = create_engine(DATABASE_URL, echo=True)
Session = scoped_session(sessionmaker(bind=engine))
Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))

Base.metadata.create_all(engine)

# === TurboGears Controller ===
class RootController(TGController):

    @expose('json')
    def people(self):
        response.headers['Access-Control-Allow-Origin'] = '*'
        session = Session()
        try:
            people = session.query(Person).all()
            return [{"id": p.id, "name": p.name} for p in people]
        except Exception as e:
            print(f"ERROR in /people: {e}")
            response.status_code = 500
            return {"error": "Internal Server Error"}
        finally:
            session.close()

    @expose('json')
    def add(self, name=None):
        response.headers['Access-Control-Allow-Origin'] = '*'
        session = Session()
        try:
            if not name:
                response.status_code = 400
                return {"error": "Name required"}
            person = Person(name=name)
            session.add(person)
            session.commit()
            return {"success": True, "id": person.id}
        except Exception as e:
            print(f"ERROR in /add: {e}")
            response.status_code = 500
            return {"error": "Internal Server Error"}
        finally:
            session.close()

    @expose('json')
    def delete(self, id=None):
        response.headers['Access-Control-Allow-Origin'] = '*'
        session = Session()
        try:
            if not id:
                response.status_code = 400
                return {"error": "ID required"}
            person = session.query(Person).get(int(id))
            if not person:
                response.status_code = 404
                return {"error": "Not found"}
            session.delete(person)
            session.commit()
            return {"success": True}
        except Exception as e:
            print(f"ERROR in /delete: {e}")
            response.status_code = 500
            return {"error": "Internal Server Error"}
        finally:
            session.close()

    @expose()
    def index(self):
        return "<h1>TurboGears API OK</h1>"

# === App Configuration ===
config = AppConfig(minimal=True)
config.renderers = ['json']
config.default_renderer = 'json'
config.root_controller = RootController()
app = config.make_wsgi_app()

if __name__ == '__main__':
    from wsgiref.simple_server import make_server
    print("Running on http://localhost:8080")
    server = make_server('0.0.0.0', 8080, app)
    server.serve_forever()
