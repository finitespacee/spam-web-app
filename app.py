from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = []
    if request.method == "POST":
        word = request.form.get("word")
        times = int(request.form.get("times"))
        result = [word for _ in range(times)]
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)