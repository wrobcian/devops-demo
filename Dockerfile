FROM python:3.11-slim

LABEL maintainer="twoj.email@example.com"
LABEL description="DevOps Demo Application"

ENV ENVIRONMENT=production
ENV APP_VERSION=1.0.0
ENV PORT=5000

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN useradd -m appuser
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]