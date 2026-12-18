FROM python:3.11-slim

WORKDIR /app

COPY hello.py .

COPY notes/sample.txt /app/notes/sample.txt

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "hello.py"]