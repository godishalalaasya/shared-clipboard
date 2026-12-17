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
    # 127.0.0.1 means only this laptop can open the page.
    app.run(host="127.0.0.1", port=8000, debug=False)
