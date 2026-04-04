from flask import Flask, jsonify
import redis
import os
import json

app = Flask(__name__)
redis_host = os.getenv('REDIS_HOST', 'redis-store')
client = redis.Redis(host=redis_host, port=6379, decode_responses=True)

@app.route('/')
def index():
    return """
    <html>
        <head>
            <title>System Heartbeat Logs</title>
            <script>
                setInterval(function() {
                    fetch('/api/logs')
                        .then(response => response.json())
                        .then(data => {
                            let rows = '';
                            data.forEach((item, index) => {
                                rows += `<tr>
                                            <td>${index + 1}</td>
                                            <td style="font-family: monospace;">${item.timestamp}</td>
                                            <td style="color: blue; font-weight: bold;">${item.status}</td>
                                         </tr>`;
                            });
                            document.getElementById('log-table').innerHTML = rows;
                        });
                }, 1000);
            </script>
        </head>
        <body style="text-align: center; font-family: sans-serif; background-color: #fafafa;">
            <h1>test check again </h1>
            <p>가장 최근 10개의 하트비트 신호를 실시간으로 추적합니다.</p>
            <table border="1" style="margin: 0 auto; width: 50%; border-collapse: collapse; background-color: white; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                <thead style="background-color: #444; color: white;">
                    <tr>
                        <th style="padding: 10px;">Sequence</th>
                        <th>Timestamp</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody id="log-table" style="text-align: center;">
                    <tr><td colspan="3">Waiting for logs...</td></tr>
                </tbody>
            </table>
        </body>
    </html>
    """

@app.route('/api/logs')
def get_logs():
    raw_data = client.lrange('time_log', 0, 9)
    logs = [json.loads(d) for d in raw_data]
    return jsonify(logs)

if __name__ == '__main__':
    # debug=True를 넣으면 파일이 sync되는 순간 Flask가 알아서 재시작합니다.
    app.run(host='0.0.0.0', port=5000, debug=True)
