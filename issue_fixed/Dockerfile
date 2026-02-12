FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy application files
COPY app/ ./app/
COPY data/ ./data/
COPY tests/ ./tests/
COPY auto_test.py .

# Create logs directory
RUN mkdir -p logs

# Run tests
CMD ["python", "auto_test.py"]
