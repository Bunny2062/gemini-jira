#jira
# Use a lightweight Python image
FROM python:3.11-slim

# Set work directory
WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app.py .

# Cloud Run listens on $PORT (default 8080), so we respect that
ENV PORT=8080

# Use gunicorn to run the Flask app
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 app:app