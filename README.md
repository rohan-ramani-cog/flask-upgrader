# Task Management API

A Flask-based REST API for managing users and tasks. This application demonstrates a typical Python web service that requires version upgrades and dependency management.

## Current Stack

- **Python**: 3.8
- **Framework**: Flask 2.0.3
- **Database**: SQLAlchemy with SQLite
- **Testing**: pytest
- **CI/CD**: GitHub Actions

## Features

- User management (CRUD operations)
- Task management with user associations
- RESTful API endpoints
- SQLite database with SQLAlchemy ORM
- CORS support for cross-origin requests
- Comprehensive test coverage
- Automated CI/CD pipeline

## API Endpoints

### Users
- `GET /api/users` - List all users
- `POST /api/users` - Create a new user
- `GET /api/users/<id>` - Get user details
- `PUT /api/users/<id>` - Update user
- `DELETE /api/users/<id>` - Delete user
- `GET /api/users/<id>/tasks` - Get all tasks for a user

### Tasks
- `GET /api/tasks` - List all tasks
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/<id>` - Get task details
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

### Statistics
- `GET /api/stats` - Get application statistics

## Installation

```bash
# Create virtual environment
python3.8 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

The API will be available at `http://localhost:5000`

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_api.py -v
```

## Development

### Database Initialization

The database is automatically created on first run. To reset the database:

```bash
rm app.db
python app.py
```

### Environment Variables

- `DATABASE_URL` - Database connection string (default: `sqlite:///app.db`)
- `SECRET_KEY` - Flask secret key (default: `dev-secret-key`)

## CI/CD Pipeline

The project includes a GitHub Actions workflow that:
- Runs on Python 3.8
- Installs dependencies
- Runs the test suite
- Reports test coverage

## Known Compatibility Issues

This project uses Python 3.8 and has several patterns that may need attention when upgrading to newer Python versions:

1. **collections.Mapping** - Deprecated in Python 3.3, removed in Python 3.10
2. **@app.before_first_request** - Deprecated in Flask 2.3+
3. **datetime.utcnow()** - Deprecated in Python 3.12
4. **SQLAlchemy patterns** - May need updates for SQLAlchemy 2.0+

## License

MIT License
