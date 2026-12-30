"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

# Ganti teks ini dengan nama kelompok yang sebenarnya.
NAMA_KELOMPOK = "Kelompok 12"


@app.route("/")
def index():
    waktu_server = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Aplikasi FoodGo - Tugas 12</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f8;
                margin: 0;
                padding: 40px 16px;
                color: #222;
            }}
            main {{
                max-width: 650px;
                margin: 50px auto;
                padding: 32px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 4px 18px rgba(0,0,0,.08);
                text-align: center;
            }}
            h1 {{ color: #176b55; }}
            .info {{ margin: 18px 0; line-height: 1.6; }}
            code {{ background: #eef2f4; padding: 4px 8px; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <main>
            <h1>Aplikasi FoodGo</h1>
            <p class="info">Aplikasi Flask sederhana untuk implementasi Platform as a Service (PaaS).</p>
            <p><strong>Nama Kelompok:</strong> {NAMA_KELOMPOK}</p>
            <p><strong>Waktu Server:</strong> {waktu_server}</p>
            <p><strong>Status:</strong> Aplikasi berjalan</p>
            <p>Endpoint pemeriksaan: <code>/health</code></p>
        </main>
    </body>
    </html>
    """


@app.route("/health")
def health():
    waktu_server = datetime.datetime.now().isoformat(timespec="seconds")
    return jsonify({
        "status": "ok",
        "timestamp": waktu_server
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
