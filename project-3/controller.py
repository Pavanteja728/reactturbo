from tg import TGController,expose,request,response,AppConfig

from model import Person,Session

from wsgiref.simple_server import make_server

class RootController(TGController):
    @expose('json')
    def people(self):
        response.headers['Access-Control-Allow-Origin'] = '*'
        session=Session()
        try:
            people=session.query(Person).all()
            return [{"id":p.id, "name":p.name} for p in people]
        except Exception as e:
            print(f"Error fetching people: {e}")
            response.status_code = 500
            return {"error": "Internal Server Error"}
        finally:
            session.close()
    @expose('json')
    def add(self, name=None):
        """ Add a person """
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
            print(f"Error adding person: {e}")
            response.status_code = 500
            return {"error": "Internal Server Error"}
        finally:
            session.close()
    @expose(content_type='text/html')
    def index(self):
        with open("templates/index.html") as f:
            return f.read()

