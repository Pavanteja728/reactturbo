from tg import AppConfig,TGController,expose

from wsgiref.simple_server import make_server

class RootController(TGController):
    @expose('index.html')
    def index(self):
        return {}
    @expose()
    def submit(self,username=None):
        return f"Hello, {username or 'Guest'}"
config=AppConfig(minimal=True)
config.renderers=["mako"]
config['use_dotted_templatenames'] = False
config.paths['templates']=['templates']
config.root_controller=RootController()
app=config.make_wsgi_app()

if __name__=="__main__":
    print("Running on 8080")
    make_server("localhost",8080,app).serve_forever()
















# from tg import AppConfig, TGController, expose
# from wsgiref.simple_server import make_server

# class RootController(TGController):
#     @expose('index.html')  # Render templates/index.html
#     def index(self):
#         return {}

#     @expose()
#     def submit(self, username=None):
#         return f"Hello, {username or 'Guest'}!"

# config = AppConfig(minimal=True)
# config.renderers = ['mako']
# config['use_dotted_templatenames'] = False  # Important!
# config.paths['templates'] = ['templates']
# config.root_controller = RootController()

# app = config.make_wsgi_app()

# if __name__ == "__main__":
#     print("Running on http://localhost:8080")
#     make_server('localhost', 8080, app).serve_forever()
