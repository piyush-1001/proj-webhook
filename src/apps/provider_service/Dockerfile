FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml poetry.lock* ./

RUN pip install poetry

RUN poetry config virtualenvs.create false

RUN poetry install --no-interaction --no-ansi --no-root

COPY . .

EXPOSE 9000

CMD ["uvicorn", "main_provider:app", "--host", "0.0.0.0", "--port", "9000", "--app-dir", "src"]
