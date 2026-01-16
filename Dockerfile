FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install -U pip && pip install -e ".[dev]"
CMD ["basenet", "--nodes", "30", "--p", "0.12", "--seed", "7"]
