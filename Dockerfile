FROM docker.io/library/python:3.12-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
CMD ["python", "batch_runner.py"]
