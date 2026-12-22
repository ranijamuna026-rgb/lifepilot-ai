# AeroStream API

AeroStream is a high-performance, scalable RESTful API service designed for real-time data processing and seamless integration. Built with production-grade architectural patterns, it features robust authentication, automated documentation, and containerized deployment workflows.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Environment Configuration](#environment-configuration)
- [Development](#development)
- [Docker Deployment](#docker-deployment)
- [Testing](#testing)
- [API Documentation](#api-documentation)
- [License](#license)

## Features

- **High Performance:** Asynchronous I/O handling with optimized database queries.
- **Security:** JWT-based authentication, CORS configuration, and security headers (Helmet).
- **Scalability:** Stateless architecture ready for horizontal scaling.
- **Reliability:** Comprehensive unit and integration test coverage.
- **Observability:** Structured logging and health check endpoints.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js**: v18.x or higher
- **Docker**: 20.10.x or higher
- **Docker Compose**: v2.x or higher
- **Package Manager**: npm or yarn

## Quick Start

The fastest way to get the service running is using Docker:

# Clone the repository
git clone https://github.com/organization/aerostream-api.git
cd aerostream-api

# Create environment file
cp .env.example .env

# Start the application using Docker Compose
docker-compose up -d

The API will be available at `http://localhost:8080`.

## Environment Configuration

Configuration is managed via environment variables. Create a `.env` file in the root directory:

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Application port | `8080` |
| `NODE_ENV` | Environment (development/production) | `development` |
| `DB_URL` | PostgreSQL connection string | `postgres://user:pass@localhost:5432/db` |
| `REDIS_URL` | Redis connection string | `redis://localhost:6379` |
| `JWT_SECRET` | Secret key for token signing | `change-me-in-production` |

## Development

To run the project locally for development purposes:

1. **Install dependencies:**
      npm install
   
2. **Run database migrations:**
      npm run migration:run
   
3. **Start in development mode (with hot-reload):**
      npm run dev
   
## Docker Deployment

This project includes a multi-stage `Dockerfile` to ensure small image sizes and secure production builds.

### Build the image
docker build -t aerostream-api:latest .

### Run with Docker Compose
To start the API along with its required services (PostgreSQL, Redis):

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f app

# Stop services
docker-compose down

## Testing

AeroStream uses a comprehensive testing suite to ensure code quality.

# Run unit tests
npm run test

# Run integration tests
npm run test:e2e

# Generate coverage report
npm run test:cov

## API Documentation

Once the application is running, you can access the interactive API documentation (Swagger/OpenAPI):

- **Swagger UI:** `http://localhost:8080/docs`
- **JSON Spec:** `http://localhost:8080/docs-json`

## Project Structure

├── src/
│   ├── config/         # Environment and global configurations
│   ├── controllers/    # Route handlers
│   ├── middleware/     # Custom Express middleware
│   ├── models/         # Database schemas/entities
│   ├── services/       # Business logic layer
│   ├── utils/          # Helper functions
│   └── app.ts          # Application entry point
├── tests/              # Test suites
├── Dockerfile          # Production Docker configuration
├── docker-compose.yml  # Local orchestration
└── package.json        # Dependencies and scripts

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.