# Use an official lightweight Python image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Command to run the app
# host 0.0.0.0 is CRITICAL for docker/deployment (makes it accessible outside the container)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]