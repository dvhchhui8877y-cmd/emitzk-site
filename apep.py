from flask import Flask, request, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>سلام استاد 👋</h1><p>این یک دموی سایت من است.</p>"

if __name__ == "__main__":
    app.run(debug=True)
