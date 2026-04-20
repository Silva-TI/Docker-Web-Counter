FROM python:3.11-alpine

# buat user non-root
RUN adduser -D appuser

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

USER appuser

CMD ["python", "app.py"]