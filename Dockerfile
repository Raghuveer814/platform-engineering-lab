FROM python:3.11
WORKDIR /app
EXPOSE 8000
COPY backend/requirements.txt ./requirements.txt
COPY backend ./backend
RUN pip install --no-cache-dir -r requirements.txt
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
