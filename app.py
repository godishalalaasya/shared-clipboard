from flask import Flask, render_template, request

app = Flask(__name__)

# Saved items live in memory, newest first, and disappear when the server stops.
saved_items = []
MAX_ITEMS = 5


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        text = request.form.get("text", "")
        saved_items.insert(0, text)
        if len(saved_items) > MAX_ITEMS:
            saved_items.pop()
    return render_template("index.html", saved_items=saved_items)


if __name__ == "__main__":
    # 0.0.0.0 means other devices on the same Wi-Fi can open the page too.
    app.run(host="0.0.0.0", port=8000, debug=False)
