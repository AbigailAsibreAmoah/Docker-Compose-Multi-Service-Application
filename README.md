# Docker Compose Multi-Service Application

A demonstration of containerizing and orchestrating frontend and backend services using Docker Compose.

## Overview

This project includes:
- Frontend service running on NGINX
- Backend REST API built with Flask
- Docker Compose orchestration

## Quick Start

### Prerequisites
- Docker Desktop installed and running

### Setup
```bash
# Clone the repository
git clone https://github.com/your-username/docker-compose-activity.git
cd docker-compose-activity

# Build and run services
docker-compose up --build
```

### Access
- Frontend: http://localhost:8080
- Backend API: http://localhost:5000

## Project Structure

```
docker-compose-activity/
├── docker-compose.yml
├── frontend/
│   ├── Dockerfile
│   └── index.html
└── backend/
    ├── Dockerfile
    └── app.py
```

## Services

### Frontend
- Technology: NGINX
- Port: 8080
- Serves static HTML content

### Backend
- Technology: Flask (Python)
- Port: 5000
- Provides REST API endpoints

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/api/status` | Service health check |
| GET | `/api/message` | Sample data endpoint |

## Docker Commands

### Basic Operations
```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Stop services
docker-compose stop

# Remove containers
docker-compose down

# Rebuild services
docker-compose up --build
```

### Monitoring
```bash
# View service status
docker-compose ps

# View logs
docker-compose logs

# View logs for specific service
docker-compose logs backend

# Follow logs in real-time
docker-compose logs -f
```

## Development

### Making Changes
1. Edit files in `frontend/` or `backend/` directories
2. Rebuild with `docker-compose up --build`

### Testing
```bash
# Test frontend
curl http://localhost:8080

# Test backend
curl http://localhost:5000
curl http://localhost:5000/api/status
```

## Troubleshooting

### Common Issues
- **Port in use**: Change ports in `docker-compose.yml`
- **Docker not running**: Start Docker Desktop
- **Build failures**: Run `docker-compose build --no-cache`

### Debug Commands
```bash
# Check Docker status
docker --version
docker ps

# Clean up
docker system prune
```
