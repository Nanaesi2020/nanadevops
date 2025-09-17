# Python image as the base image (consider version 3.9)
FROM python:3.9

# Set the working directory inside the container as /app
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["python", "app.py"]
RUN pip install --no-cache-dir -r requirements.txt
