# =============================================================
# DOCKER COMMANDS (run from the project root directory):
#
# Build image:
#   docker build -t campaign-analyzer .
#
# Run container:
#   docker run -d -p 8000:8000 --env-file .env --name campaign-analyzer-container campaign-analyzer
#
# Stop container:
#   docker stop campaign-analyzer-container
#
# Remove container:
#   docker rm campaign-analyzer-container
#
# Rebuild + restart after code changes:
#   docker stop campaign-analyzer-container
#   docker rm campaign-analyzer-container
#   docker build -t campaign-analyzer .
#   docker run -d -p 8000:8000 --env-file .env --name campaign-analyzer-container campaign-analyzer
#
# View logs:
#   docker logs campaign-analyzer-container
#
# API available at: http://localhost:8000
# Swagger UI at:    http://localhost:8000/docs
# =============================================================

# Use an official Python runtime as a parent image
FROM python:3.13-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Run the FastAPI app with uvicorn
CMD ["uvicorn", "03_campaign_analyzer:app", "--host", "0.0.0.0", "--port", "8000"]
