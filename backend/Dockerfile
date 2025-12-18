FROM python:3.11-slim

WORKDIR /app

COPY . /app/backend

ENV PYTHONPATH=/app
ENV FLASK_APP=backend.manage:app

WORKDIR /app/backend

RUN pip install --no-cache-dir -r requirements.txt
RUN chmod +x entrypoint.sh

ENTRYPOINT ["./entrypoint.sh"]
