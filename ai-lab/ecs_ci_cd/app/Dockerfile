FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Force stdout/stderr to be unbuffered so logs appear immediately in CloudWatch
ENV PYTHONUNBUFFERED=1

CMD ["python", "app.py"]
