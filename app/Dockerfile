FROM python:3.11-slim

WORKDIR /app
ARG APP_NAME=api
ENV APP_NAME=${APP_NAME}
ENV APP_PORT=5000

# Sistem bağımlılıkları
RUN pip install --no-cache-dir --upgrade pip

# Python bağımlılıkları
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Uygulama
COPY main.py .

EXPOSE 5000
CMD ["python", "main.py"]