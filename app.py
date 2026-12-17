from flask import Flask, render_template, request

app = Flask(__name__)

# For now the saved text lives in memory and disappears when the server stops.
saved_text = ""


@app.route("/", methods=["GET", "POST"])
def home():
    global saved_text
    if request.method == "POST":
        saved_text = request.form.get("text", "")
    return render_template("index.html", saved_text=saved_text)


if __name__ == "__main__":
    # 0.0.0.0 means other devices on the same Wi-Fi can open the page too.
    app.run(host="0.0.0.0", port=8000, debug=False)
