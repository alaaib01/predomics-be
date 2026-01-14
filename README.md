# Predomics Backend

FastAPI backend application serving a React frontend.

## 🏗️ Project Structure

```
predomics-be/
├── main.py                 # Application entry point
├── app/
│   ├── __init__.py
│   ├── api/                # API endpoints
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── router.py   # Main API router
│   │       └── endpoints/  # Individual endpoint modules
│   │           ├── __init__.py
│   │           ├── health.py
│   │           └── example.py
│   ├── core/               # Core functionality
│   │   ├── __init__.py
│   │   ├── config.py       # Configuration management
│   │   ├── dependencies.py # Dependency injection
│   │   ├── exceptions.py   # Custom exceptions
│   │   └── logging.py      # Logging configuration
│   ├── middleware/         # Custom middleware
│   │   ├── __init__.py
│   │   ├── error_handler.py
│   │   └── request_id.py
│   ├── models/             # Database models (ORM)
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Business logic layer
│   ├── utils/              # Utility functions
│   └── static.py           # Static file serving
├── dist/                   # React build output (gitignored)
├── tests/                  # Test suite
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- pip or pipenv

### Installation

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run the application**
   ```bash
   # Development mode with auto-reload
   python main.py
   
   # Or using uvicorn directly
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Access the application**
   - API Documentation: http://localhost:8000/api/docs
   - Alternative Docs: http://localhost:8000/api/redoc
   - Health Check: http://localhost:8000/api/v1/health
   - React App: http://localhost:8000/ (after building frontend)

## 📦 Building with React Frontend

The FastAPI server is configured to serve your React application from the `dist/` directory.

1. Build your React app (from `predomics-ui`):
   ```bash
   npm run build
   ```

2. Copy the build to backend:
   ```bash
   cp -r predomics-ui/dist predomics-be/dist
   ```

3. The FastAPI server will automatically serve the React app at the root URL

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_example.py
```

## 📝 Adding New Features

### 1. Add a new API endpoint

Create a new file in `app/api/v1/endpoints/`:

```python
# app/api/v1/endpoints/users.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_users():
    return {"users": []}
```

Register it in `app/api/v1/router.py`:

```python
from app.api.v1.endpoints import users

api_router.include_router(users.router, prefix="/users", tags=["Users"])
```

### 2. Add database models

Add SQLAlchemy models in `app/models/`:

```python
# app/models/user.py
from sqlalchemy import Column, Integer, String
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
```

### 3. Add Pydantic schemas

Add request/response schemas in `app/schemas/`:

```python
# app/schemas/user.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    name: str

class UserResponse(BaseModel):
    id: int
    email: str
    name: str
```

### 4. Add business logic

Add service layer code in `app/services/`:

```python
# app/services/user_service.py
class UserService:
    async def create_user(self, user_data):
        # Business logic here
        pass
```

## 🔒 Security Best Practices

- ✅ Always use environment variables for secrets
- ✅ Enable HTTPS in production
- ✅ Implement proper authentication/authorization
- ✅ Validate all inputs with Pydantic
- ✅ Use CORS carefully - don't allow all origins in production
- ✅ Keep dependencies updated
- ✅ Use rate limiting for public endpoints

## 🚢 Deployment

### Using Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Using Databricks (as per your deploy.sh)

The project is already configured for Databricks deployment. Run:

```bash
./deploy.sh
```

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Run tests
4. Submit a pull request

## 📄 License

[Your License Here]
