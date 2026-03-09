FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    openjdk-17-jdk \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

COPY ../../requirements.txt /app/requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY ../../ /app

CMD ["python"]