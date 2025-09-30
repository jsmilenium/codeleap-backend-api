# CodeLeap Backend API

Complete REST API backend for the CodeLeap coding test. Implements CRUD operations for posts using Django, Django REST Framework, and PostgreSQL, fully containerized with Docker.

## 🚀 Features

- ✅ Complete REST API with Posts CRUD
- ✅ Django 4.2 + Django REST Framework
- ✅ PostgreSQL 15 database
- ✅ Docker and Docker Compose for easy setup
- ✅ CORS enabled for local testing
- ✅ Seed data to populate the database
- ✅ Django admin interface
- ✅ Proper validations
- ✅ Correct HTTP responses (200, 201, 204, 400, 404)

## 📋 Data Structure

### Post Model
```json
{
  "id": "integer (auto-incremented)",
  "username": "string (required)",
  "title": "string (required)",
  "content": "string (required)",
  "created_datetime": "datetime (auto-generated, immutable)"
}
```

## 🔌 API Endpoints

Base URL: `http://localhost:8000/api/posts/`

### 1. **Create Post**
- **Method:** `POST`
- **URL:** `/api/posts/`
- **Body:**
```json
{
  "username": "string",
  "title": "string",
  "content": "string"
}
```
- **Response:** `201 Created` - Returns created post with `id` and `created_datetime`

### 2. **List Posts**
- **Method:** `GET`
- **URL:** `/api/posts/`
- **Response:** `200 OK` - Array of posts
```json
[
  {
    "id": 1,
    "username": "john_doe",
    "created_datetime": "2024-01-15T10:30:00Z",
    "title": "My Post",
    "content": "Post content"
  }
]
```

### 3. **Update Post**
- **Method:** `PATCH`
- **URL:** `/api/posts/{id}/`
- **Body (partial):**
```json
{
  "title": "Updated Title",
  "content": "Updated Content"
}
```
- **Response:** `200 OK` - Returns updated post
- **Note:** Cannot modify `id`, `username`, or `created_datetime`

### 4. **Delete Post**
- **Method:** `DELETE`
- **URL:** `/api/posts/{id}/`
- **Response:** `204 No Content`

## 🛠️ Technologies Used

- Python 3.12
- Django 4.2.7
- Django REST Framework 3.14.0
- PostgreSQL 15
- Docker & Docker Compose
- psycopg2-binary (PostgreSQL adapter)
- django-cors-headers (CORS support)
- gunicorn (WSGI server)

## 📦 Installation and Setup

### Prerequisites

1. **Install Docker Desktop on Windows**
   - Download from: https://www.docker.com/products/docker-desktop
   - Install and start Docker Desktop
   - Make sure Docker is running (system tray icon)

### Steps to Run the Project

1. **Clone the repository**
```bash
git clone <REPOSITORY_URL>
cd codeleap_backend
```

2. **Build and start containers**
```bash
docker-compose up --build
```

This command will:
- Download necessary images (Python 3.12, PostgreSQL 15)
- Build the Django application container
- Create and start PostgreSQL database
- Run migrations automatically
- Create a superuser (admin/admin123)
- Collect static files
- Start the server on port 8000

3. **Wait for the message:**
```
Starting server...
Django version 4.2.7, using settings 'myproject.settings'
Starting development server at http://0.0.0.0:8000/
```

4. **API is ready!**
- API: http://localhost:8000/api/posts/
- Admin: http://localhost:8000/admin/ (username: `admin`, password: `admin123`)

### Populate Database with Sample Data (Optional)

In another terminal, run:
```bash
docker-compose exec web python manage.py seed_data
```

This will create 3 sample posts in the database.

## 🧪 Testing the Endpoints

### Using cURL (Windows PowerShell/CMD)

#### 1. Create a Post
```bash
curl -X POST http://localhost:8000/api/posts/ -H "Content-Type: application/json" -d "{\"username\":\"test_user\",\"title\":\"My First Post\",\"content\":\"This is the content of my first post!\"}"
```

#### 2. List All Posts
```bash
curl http://localhost:8000/api/posts/
```

#### 3. Update a Post (replace {id} with actual ID)
```bash
curl -X PATCH http://localhost:8000/api/posts/1/ -H "Content-Type: application/json" -d "{\"title\":\"Updated Title\",\"content\":\"Updated content here\"}"
```

#### 4. Delete a Post (replace {id} with actual ID)
```bash
curl -X DELETE http://localhost:8000/api/posts/1/
```

### Using Postman

1. Import the collection or create requests manually
2. Configure base URL: `http://localhost:8000/api/posts/`
3. For POST/PATCH, add header: `Content-Type: application/json`
4. Use the JSON examples above in the body

### Using DRF Browsable API

Access `http://localhost:8000/api/posts/` in your browser to use Django REST Framework's interactive web interface.

## 🗂️ Project Structure

```
codeleap_backend/
├── myproject/              # Main Django project
│   ├── __init__.py
│   ├── settings.py         # Settings (DB, CORS, DRF)
│   ├── urls.py             # Main URLs
│   ├── wsgi.py
│   └── asgi.py
├── posts/                  # Posts app
│   ├── migrations/         # Database migrations
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py  # Seed script
│   ├── __init__.py
│   ├── admin.py            # Admin interface
│   ├── apps.py
│   ├── models.py           # Post model
│   ├── serializers.py      # DRF serializers
│   ├── views.py            # ViewSets (CRUD)
│   └── urls.py             # API URLs
├── Dockerfile              # Django container
├── docker-compose.yml      # Orchestration (DB + Web)
├── entrypoint.sh          # Initialization script
├── requirements.txt        # Python dependencies
├── manage.py              # Django CLI
└── README.md              # This file
```

## 🐳 Useful Docker Commands

### Stop containers
```bash
# Press Ctrl+C in the terminal where docker-compose is running
docker-compose down
```

### Stop and remove volumes (cleans database)
```bash
docker-compose down -v
```

### View logs
```bash
docker-compose logs -f web
```

### Run Django commands inside container
```bash
# Create migrations
docker-compose exec web python manage.py makemigrations

# Apply migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Django shell
docker-compose exec web python manage.py shell

# Seed data
docker-compose exec web python manage.py seed_data
```

### Rebuild containers (after code changes)
```bash
docker-compose up --build
```

## 🔧 Configuration

### Environment Variables

Configured in `docker-compose.yml`:

```yaml
POSTGRES_DB=codeleap_db
POSTGRES_USER=codeleap_user
POSTGRES_PASSWORD=codeleap_pass
DB_HOST=db
DB_PORT=5432
DEBUG=True
SECRET_KEY=django-insecure-dev-key-for-testing
```

**⚠️ IMPORTANT:** In production, use secure environment variables and never commit secrets to code!

### CORS

CORS is configured to accept requests from any origin (`CORS_ALLOW_ALL_ORIGINS = True` in `settings.py`). This is suitable for local development and testing.

## 📝 Implemented Validations

- ✅ Required fields on create: `username`, `title`, `content`
- ✅ Required fields on update: at least `title` or `content`
- ✅ `id`, `username`, and `created_datetime` are immutable on update
- ✅ Appropriate HTTP responses:
  - `200 OK` - Successful GET, PATCH
  - `201 Created` - Successful POST
  - `204 No Content` - Successful DELETE
  - `400 Bad Request` - Invalid data
  - `404 Not Found` - Post not found

## 🚀 Deploy to GitHub

### 1. Initialize Git
```bash
git init
```

### 2. Add files
```bash
git add .
```

### 3. Initial commit
```bash
git commit -m "Initial commit: CodeLeap Backend CRUD API"
```

### 4. Create repository on GitHub
- Go to https://github.com/new
- Create a repository (e.g., `codeleap-backend-api`)
- **DO NOT** initialize with README (we already have one)

### 5. Add remote and push
```bash
git remote add origin https://github.com/YOUR_USERNAME/codeleap-backend-api.git
git branch -M main
git push -u origin main
```

## 🎯 Implemented Features

### Core (Required)
- ✅ Complete Posts CRUD
- ✅ Django + DRF
- ✅ PostgreSQL as database
- ✅ Docker containerized
- ✅ Validations and error handling
- ✅ CORS enabled
- ✅ No authentication (public)
- ✅ Seed script

### Additional
- ✅ Configured admin interface
- ✅ Clean and commented code
- ✅ Automated entrypoint script
- ✅ PostgreSQL healthcheck
- ✅ Ordering by date (most recent first)
- ✅ Gunicorn for production

## 📞 Troubleshooting

### Port 8000 already in use
```bash
# Change the port in docker-compose.yml:
ports:
  - "8001:8000"  # Access via localhost:8001
```

### Database connection error
```bash
# Make sure PostgreSQL is healthy
docker-compose ps

# Restart containers
docker-compose down
docker-compose up
```

### Code changes not appearing
```bash
# Rebuild containers
docker-compose up --build
```

## 📄 License

This project was developed as part of the CodeLeap coding test.

## 👨‍💻 Developed by

Backend API developed following CodeLeap test specifications.

---

**🎉 Ready! Your CodeLeap API is running! 🎉**