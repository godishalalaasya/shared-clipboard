from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Shared Clipboard</title>
  </head>
  <body>
    <h1>Shared Clipboard</h1>
    <p>Hello from my laptop! This is some made-up placeholder text.</p>
  </body>
</html>
"""


if __name__ == "__main__":
    # 127.0.0.1 means only this laptop can open the page.
    app.run(host="127.0.0.1", port=8000, debug=False)
