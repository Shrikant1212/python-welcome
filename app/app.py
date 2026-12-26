import html
import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

WELCOME_MESSAGE = os.environ.get(
    "WELCOME_MESSAGE", "Welcome to Shrikant's Kubernetes Lab"
)
APP_VERSION = os.environ.get("APP_VERSION", "dev")
POD_NAME = os.environ.get("POD_NAME", socket.gethostname())


@app.get("/")
def index():
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Python Welcome</title>
  <style>
    body {{ font-family: -apple-system, system-ui, sans-serif; margin: 0;
           min-height: 100vh; display: grid; place-items: center;
           background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
           color: #fff; }}
    .card {{ text-align: center; padding: 3rem 4rem; border-radius: 16px;
             background: rgba(255,255,255,.08); }}
    h1 {{ margin: 0 0 .5rem; font-size: 2.4rem; }}
    p {{ margin: .25rem 0; opacity: .85; }}
    code {{ background: rgba(0,0,0,.35); padding: .15rem .45rem; border-radius: 6px; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>{html.escape(WELCOME_MESSAGE, quote=False)}</h1>
    <p>Sample Python (Flask) app, built by Tekton, deployed by Argo CD.</p>
    <p>Pod: <code>{POD_NAME}</code></p>
    <p>Version: <code>{APP_VERSION}</code></p>
  </div>
</body>
</html>"""


@app.get("/healthz")
def healthz():
    return jsonify(status="ok", pod=POD_NAME, version=APP_VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
