FROM python:3.11-slim

WORKDIR /web

COPY requirements.txt .

RUN pip3 install -r requirements.txt

COPY app .

EXPOSE 8000

CMD ["uvicorn", "server.webapp:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]