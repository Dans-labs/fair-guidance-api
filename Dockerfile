
FROM python:3.11-slim
WORKDIR /code
COPY pyproject.toml poetry.lock* /code/
RUN pip install poetry && poetry install --no-root
COPY . /code
CMD ["poetry", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
