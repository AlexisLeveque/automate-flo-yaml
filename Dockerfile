FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOST=0.0.0.0 PORT=8080
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --system --no-create-home app
COPY automate_flo ./automate_flo
COPY docs ./docs
USER app
EXPOSE 8080
CMD ["python", "-m", "automate_flo", "serve"]
