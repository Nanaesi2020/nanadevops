# PostgreSQL image as the base image
FROM postgres:latest

# Copy the initialization script into the container
COPY init.sql /docker-entrypoint-initdb.d/
EXPOSE 5432
# Expose the default PostgreSQL port




