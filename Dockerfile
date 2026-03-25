FROM python:3.14-slim

WORKDIR /app

COPY pyproject.toml uv.lock* ./
COPY . .

RUN pip install uv && uv sync

CMD ["uv", "run", "main.py"]

FROM apache/airflow:3.1.7
RUN pip install apache-airflow-providers-mysql mysqlclient