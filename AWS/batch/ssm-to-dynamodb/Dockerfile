# Use a lightweight Python base
FROM python:3.12-slim

# Set environment variables for better logging and no extra cache files
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Set working directory
WORKDIR /app

# Copy and install dependencies first (faster build times)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your source code
COPY . .

# Run as a non-root user for security
RUN groupadd -r appuser && useradd -r -g appuser appuser
USER appuser

# Run your app
CMD ["python", "app.py"]
