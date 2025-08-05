from webtest import TestApp
from app import app  

def test_index():
    testapp = TestApp(app)
    response = testapp.get('/')
    assert 'Hello World' in response.text