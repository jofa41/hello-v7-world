from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <title>Hello v7 World</title>
  <style>
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
      background: #111827;
      color: white;
    }
    .card {
      text-align: center;
      padding: 40px;
      border: 1px solid rgba(255,255,255,0.18);
      border-radius: 24px;
      background: rgba(255,255,255,0.06);
      box-shadow: 0 20px 50px rgba(0,0,0,0.28);
    }
    h1 {
      margin: 0;
      font-size: 42px;
      letter-spacing: 0.02em;
    }
    p {
      margin: 16px 0 0;
      color: #d1d5db;
      font-size: 16px;
    }
  </style>
</head>
<body>
  <div class="card">
    <h1>Hello v7 World</h1>
    <p>Mission: 世界最小Web公開、成功。</p>
  </div>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
