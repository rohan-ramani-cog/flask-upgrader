import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, db

@pytest.fixture
def client():
    """Create a test client for the app."""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.session.remove()
            db.drop_all()

@pytest.fixture
def sample_user(client):
    """Create a sample user for testing."""
    response = client.post('/api/users', json={
        'username': 'testuser',
        'email': 'test@example.com'
    })
    return response.get_json()

@pytest.fixture
def sample_task(client, sample_user):
    """Create a sample task for testing."""
    response = client.post('/api/tasks', json={
        'title': 'Test Task',
        'description': 'This is a test task',
        'priority': 'high',
        'user_id': sample_user['id']
    })
    return response.get_json()
