from flask import Flask
import redis

app = Flask(__name__)

redis_client = redis.Redis(host='redis', port=6379)

@app.route('/')
def hello():
    count = redis_client.incr('counter')
    return f"Hello! Jumlah kunjungan: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)