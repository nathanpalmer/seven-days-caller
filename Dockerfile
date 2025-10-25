FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY audio_server.py .
COPY seven-days-audio.mp3 .

# Set port for Fly.io
ENV PORT=8080

# Expose port
EXPOSE 8080

# Run the application
CMD ["python", "audio_server.py"]
