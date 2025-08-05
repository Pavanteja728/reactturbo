# import pytest
# from webtest import TestApp
# from app import app

# @pytest.fixture
# def testapp():
#     return TestApp(app)

# def test_index_page(testapp):
#     response = testapp.get('/')
#     assert response.status_code == 200
#     assert "Enter the name" in response.text

# def test_submit_page(testapp):
#     response = testapp.post('/submit', {'username': 'Alice'})
#     assert response.status_code == 200
#     assert "Hello, Alice" in response.text
import pytest
from webtest import TestApp
from app import app

@pytest.fixture

def testapp():
    return TestApp(app)

def test_index_page(testapp):
    response=testapp.get('/')
    assert response.status_code==200
    assert "Enter the name" in response.text

def test_submit_page(testapp):
    response=testapp.post('/submit',{'username':'pavan'})
    assert response.status_code==200
    assert "Hello, pavan" in response.text
