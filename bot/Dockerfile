FROM python:3.11-slim

WORKDIR /bot

COPY requirements.txt .

RUN pip3 install -r requirements.txt

COPY app .

CMD ["python3.11", "run.py"]