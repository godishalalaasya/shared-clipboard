from flask import Flask, render_template, request

app = Flask(__name__)

# Saved items live in memory, newest first, and disappear when the server stops.
saved_items = []
MAX_ITEMS = 5
MAX_TEXT_LENGTH = 10000


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""
    draft = ""

    if request.method == "POST":
        if request.form.get("action") == "clear":
            saved_items.clear()
        else:
            draft = request.form.get("text", "").strip()
            if not draft:
                error = "Please type some text before saving."
            elif len(draft) > MAX_TEXT_LENGTH:
                error = f"That text is too long. The limit is {MAX_TEXT_LENGTH} characters."
            else:
                saved_items.insert(0, draft)
                if len(saved_items) > MAX_ITEMS:
                    saved_items.pop()
                draft = ""

    return render_template("index.html", saved_items=saved_items, error=error, draft=draft)


if __name__ == "__main__":
    # 0.0.0.0 means other devices on the same Wi-Fi can open the page too.
    app.run(host="0.0.0.0", port=8000, debug=False)
