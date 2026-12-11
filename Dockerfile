FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends default-jdk-headless && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN javac java/InvoiceService.java && pip install --no-cache-dir -r server/requirements.txt
ENV PORT=8080
CMD ["sh","-c","cd server && gunicorn app:app -b 0.0.0.0:$PORT"]
