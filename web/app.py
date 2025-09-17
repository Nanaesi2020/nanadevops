
import os
from flask import Flask
from sqlalchemy import create_engine
import redis

app = Flask(__name__)

@app.route('/')
def hello():
    # Database connection
    db_user = os.environ.get('DB_USER', 'postgres')
    db_password = os.environ.get('DB_PASSWORD', 'example')
    db_host = os.environ.get('DB_HOST', 'database')
    db_name = os.environ.get('POSTGRES_DB', 'mydb')
    db_url = f'postgresql://{db_user}:{db_password}@{db_host}:5432/{db_name}'
    try:
        engine = create_engine(db_url)
        with engine.connect() as conn:
            result = conn.execute("SELECT 1")
    except Exception as e:
        db_status = f"DB error: {e}"
    else:
        db_status = "DB connection OK"

    # Redis connection
    cache_host = os.environ.get('CACHE_HOST', 'cache')
    try:
        cache = redis.Redis(host=cache_host, port=6379)
        cache.set('test', 'Hello from cache!')
        cached = cache.get('test')
        cache_status = cached.decode() if cached else 'No cache value'
    except Exception as e:
        cache_status = f"Cache error: {e}"

    return f'Hello, World!<br>{db_status}<br>Cached value: {cache_status}'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
