from tg import AppConfig
from controller import RootController

config = AppConfig(minimal=True)
config.root_controller = RootController()
config.renderers = ['json']
config.default_renderer = 'json'

# Skip Genshi template setup
config.paths['templates'] = ['templates']

app = config.make_wsgi_app()

if __name__ == "__main__":
    from wsgiref.simple_server import make_server
    print("Running on http://localhost:8080")
    make_server("localhost", 8080, app).serve_forever()
