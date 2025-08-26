from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

file_path = "papers.csv"
df = pd.read_csv(file_path)

@app.route("/")
def index():
    papers = df.to_dict(orient="records")
    return render_template("index.html", papers=papers)

if __name__ == "__main__":
    app.run(debug=True)
