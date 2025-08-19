FROM python:3.11-slim

WORKDIR /app

COPY rename_ply.py ./

RUN pip install tqdm

ENTRYPOINT ["python", "rename_ply.py"]
