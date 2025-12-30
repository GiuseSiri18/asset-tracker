# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set environment variables
# PREVENT: Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE 1
# PREVENT: Python from buffering stdout and stderr
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies for PostgreSQL
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose port 8000 for Django
EXPOSE 8000

# Default command to start the server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
