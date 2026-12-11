FROM python:3.12-slim
WORKDIR /app
COPY app.py main.py web.py ./
EXPOSE 8000
CMD ["python", "web.py"]
