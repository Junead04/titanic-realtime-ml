FROM python:3.10-slim

WORKDIR /app

# Install dependencies first (best practice)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Run Kafka consumer (real-time prediction)
CMD ["python", "realtime/consumer.py"]
