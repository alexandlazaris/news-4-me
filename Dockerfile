FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8787

CMD ["gunicorn", "--bind", "0.0.0.0:8787", "app:app"]