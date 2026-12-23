from flask import Flask, render_template
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)

# Configurable app URL: defaults to local Streamlit URL if running locally
STREAMLIT_URL = os.environ.get("STREAMLIT_URL", "http://localhost:8502")


@app.route('/')
def home():
    return render_template('index.html', app_url=STREAMLIT_URL)


if __name__ == '__main__':
    app.run(debug=True, port=5002)
