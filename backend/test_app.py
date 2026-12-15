from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_health():
    '''Health endpoint returns OK.'''
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}

def test_agent():
    '''Agent stub returns message.'''
    response = client.get('/agent')
    assert response.status_code == 200
    assert response.json() == {'message': 'Agent ready'}

def test_reverse():
    '''Reverse endpoint reverses text.'''
    # Test reversing "hello"
    response = client.get('/reverse?text=hello')
    assert response.status_code == 200
    assert response.json() == {'reversed': 'olleh'}
    # Test empty text
    response = client.get('/reverse')
    assert response.status_code == 200
    assert response.json() == {'reversed': ''}

def test_reverse_max_length():
    '''Reverse endpoint respects max_length=1000 validation.'''
    # Test exactly 1000 characters succeeds
    response = client.get('/reverse?text=' + 'a' * 1000)
    assert response.status_code == 200
    assert response.json() == {'reversed': 'a' * 1000}
    # Test 1001 characters fails with 422 validation error
    response = client.get('/reverse?text=' + 'a' * 1001)
    assert response.status_code == 422
    # Test 999 characters succeeds
    response = client.get('/reverse?text=' + 'a' * 999)
    assert response.status_code == 200
    assert response.json() == {'reversed': 'a' * 999}
