FROM python:3.11-slim
WORKDIR /app
COPY services/api_gateway/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY services /app/services
ENV DATABASE_URL=sqlite:////app/data/malapksniffer.db
ENV UPLOAD_DIR=/app/data/uploads
RUN mkdir -p /app/data/uploads
EXPOSE 8080
CMD ["uvicorn", "services.api_gateway.app.main:app", "--host", "0.0.0.0", "--port", "8080"]
