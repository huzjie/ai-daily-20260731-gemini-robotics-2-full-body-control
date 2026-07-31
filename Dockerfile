# Multi-stage Dockerfile for Robotics Toolkit
FROM python:3.11-slim as base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Install the package
RUN pip install -e .

# Default command
CMD ["python", "-m", "robotics_toolkit"]

# Development stage
FROM base as dev
RUN pip install --no-cache-dev pytest pytest-cov black flake8
CMD ["pytest"]

# Production stage
FROM base as production
CMD ["python", "examples/demo.py"]
