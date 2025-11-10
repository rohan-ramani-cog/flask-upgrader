import pytest
import json

def test_index(client):
    """Test the index endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert 'message' in data
    assert data['message'] == 'Task Management API'
    assert 'endpoints' in data
    assert 'config' in data

def test_create_user(client):
    """Test creating a new user."""
    response = client.post('/api/users', json={
        'username': 'newuser',
        'email': 'newuser@example.com'
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data['username'] == 'newuser'
    assert data['email'] == 'newuser@example.com'
    assert 'id' in data
    assert 'created_at' in data

def test_create_user_missing_fields(client):
    """Test creating a user with missing fields."""
    response = client.post('/api/users', json={
        'username': 'incomplete'
    })
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_create_duplicate_user(client, sample_user):
    """Test creating a user with duplicate username."""
    response = client.post('/api/users', json={
        'username': sample_user['username'],
        'email': 'different@example.com'
    })
    assert response.status_code == 409
    data = response.get_json()
    assert 'error' in data

def test_get_users(client, sample_user):
    """Test getting all users."""
    response = client.get('/api/users')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]['username'] == sample_user['username']

def test_get_user(client, sample_user):
    """Test getting a specific user."""
    response = client.get(f'/api/users/{sample_user["id"]}')
    assert response.status_code == 200
    data = response.get_json()
    assert data['id'] == sample_user['id']
    assert data['username'] == sample_user['username']

def test_get_nonexistent_user(client):
    """Test getting a user that doesn't exist."""
    response = client.get('/api/users/9999')
    assert response.status_code == 404

def test_update_user(client, sample_user):
    """Test updating a user."""
    response = client.put(f'/api/users/{sample_user["id"]}', json={
        'username': 'updateduser',
        'email': 'updated@example.com'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['username'] == 'updateduser'
    assert data['email'] == 'updated@example.com'

def test_delete_user(client, sample_user):
    """Test deleting a user."""
    response = client.delete(f'/api/users/{sample_user["id"]}')
    assert response.status_code == 204
    
    # Verify user is deleted
    response = client.get(f'/api/users/{sample_user["id"]}')
    assert response.status_code == 404

def test_create_task(client, sample_user):
    """Test creating a new task."""
    response = client.post('/api/tasks', json={
        'title': 'New Task',
        'description': 'Task description',
        'priority': 'medium',
        'user_id': sample_user['id']
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data['title'] == 'New Task'
    assert data['description'] == 'Task description'
    assert data['priority'] == 'medium'
    assert data['completed'] == False
    assert data['user_id'] == sample_user['id']

def test_create_task_missing_fields(client, sample_user):
    """Test creating a task with missing fields."""
    response = client.post('/api/tasks', json={
        'title': 'Incomplete Task'
    })
    assert response.status_code == 400

def test_create_task_invalid_user(client):
    """Test creating a task with invalid user_id."""
    response = client.post('/api/tasks', json={
        'title': 'Task',
        'user_id': 9999
    })
    assert response.status_code == 404

def test_get_tasks(client, sample_task):
    """Test getting all tasks."""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1

def test_get_task(client, sample_task):
    """Test getting a specific task."""
    response = client.get(f'/api/tasks/{sample_task["id"]}')
    assert response.status_code == 200
    data = response.get_json()
    assert data['id'] == sample_task['id']
    assert data['title'] == sample_task['title']

def test_update_task(client, sample_task):
    """Test updating a task."""
    response = client.put(f'/api/tasks/{sample_task["id"]}', json={
        'title': 'Updated Task',
        'completed': True,
        'priority': 'low'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['title'] == 'Updated Task'
    assert data['completed'] == True
    assert data['priority'] == 'low'

def test_delete_task(client, sample_task):
    """Test deleting a task."""
    response = client.delete(f'/api/tasks/{sample_task["id"]}')
    assert response.status_code == 204
    
    # Verify task is deleted
    response = client.get(f'/api/tasks/{sample_task["id"]}')
    assert response.status_code == 404

def test_get_user_tasks(client, sample_user, sample_task):
    """Test getting all tasks for a user."""
    response = client.get(f'/api/users/{sample_user["id"]}/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]['user_id'] == sample_user['id']

def test_stats(client, sample_user, sample_task):
    """Test getting application statistics."""
    response = client.get('/api/stats')
    assert response.status_code == 200
    data = response.get_json()
    assert 'total_users' in data
    assert 'total_tasks' in data
    assert 'completed_tasks' in data
    assert 'pending_tasks' in data
    assert data['total_users'] >= 1
    assert data['total_tasks'] >= 1

def test_cascade_delete(client, sample_user, sample_task):
    """Test that deleting a user also deletes their tasks."""
    user_id = sample_user['id']
    task_id = sample_task['id']
    
    # Delete the user
    response = client.delete(f'/api/users/{user_id}')
    assert response.status_code == 204
    
    # Verify task is also deleted (cascade)
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 404
