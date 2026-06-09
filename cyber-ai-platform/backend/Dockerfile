# Use official lightweight Python image
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY backend/requirements.txt backend/
RUN pip install --no-cache-dir -r backend/requirements.txt

# Copy source code
COPY backend/ backend/
COPY frontend/ frontend/

# Set working directory to backend
WORKDIR /app/backend

# Expose the port Flask runs on
EXPOSE 5000

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV FLASK_APP=app.py

# Run the Flask app
CMD ["python", "app.py"]
