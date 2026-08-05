FROM python:3.13

COPY . .

RUN pip install -r requirements.txt



CMD uvicorn src.main:app --host 0.0.0.0 --port 80