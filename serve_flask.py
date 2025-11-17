from flask import Flask, request, jsonify, render_template, Response
import joblib
import pandas as pd
import os
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

APP = Flask(__name__, template_folder='templates', static_folder='static')

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'advertising_sales_predictor_final_model.joblib')


def load_model(path=None):
    p = path or MODEL_PATH
    p = os.path.abspath(p)
    if not os.path.exists(p):
        raise FileNotFoundError(f"Model file not found at {p}")
    return joblib.load(p)


MODEL = None

# Load the model at import/startup time. This avoids compatibility issues
# with Flask versions that may not expose `before_first_request` decorator.
try:
    MODEL = load_model()
except Exception as e:
    MODEL = None
    # Keep module importable even if model isn't present; endpoints will report errors.
    print(f"Warning: failed to load model during startup: {e}")


@APP.route('/')
def index():
    return render_template('index.html')


@APP.route('/health')
def health():
    return jsonify({'status': 'ok', 'model_loaded': MODEL is not None})


@APP.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    # Expecting TV, Radio, Newspaper keys
    try:
        df = pd.DataFrame([data])
        preds = MODEL.predict(df)
        return jsonify({'prediction': float(preds[0])})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@APP.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == '__main__':
    APP.run(host='0.0.0.0', port=8081)
