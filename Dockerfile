FROM python:3.12-slim
WORKDIR /app
COPY context_diet.py /app/
ENTRYPOINT ["python3", "/app/context_diet.py", "mcp"]
