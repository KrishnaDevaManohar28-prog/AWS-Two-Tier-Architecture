from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Two Tier Architecture</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #101827;
                color: white;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                text-align: center;
            }
            .container {
                background: #1e293b;
                padding: 40px;
                border-radius: 15px;
                max-width: 500px;
                margin: 20px;
            }
            h1 { color: #60a5fa; }
            .status { color: #4ade80; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Two Tier Architecture</h1>
            <h3>AWS EC2 + Python Flask</h3>
            <p class="status">Application is running successfully!</p>
            <p>Cloud Deployment: Successful</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(status="healthy")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
