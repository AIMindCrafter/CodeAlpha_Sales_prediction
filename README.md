# Advertising Sales Predictor — Flask Service

This project serves a saved machine learning model that predicts sales from advertising spend (TV, Radio, Newspaper) using a small Flask app and a minimal HTML UI.

**Contents**
- `serve_flask.py`: Flask application that loads the `advertising_sales_predictor_final_model.joblib` model and exposes endpoints.
- `advertising_sales_predictor_final_model.joblib`: Saved model file used for predictions.
- `templates/index.html`: Simple HTML form to enter inputs and get predictions.
- `requirements_flask.txt`: Python dependencies required to run the app.
- `sales_prediction.ipynb`: Notebook used to explore data and train/save the model.

**Quick Start (recommended: use a virtual environment)**

1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies

```bash
python3 -m pip install -r requirements_flask.txt
```

If you run into exact-version issues, install compatible versions manually:

```bash
python3 -m pip install Flask==2.3.3 joblib==1.3.2 pandas==2.2.2 scikit-learn==1.3.2 prometheus-client==0.16.0
```

3. Run the Flask app

```bash
python3 serve_flask.py
```

By default the app listens on `0.0.0.0:8081`. Open `http://localhost:8081/` in your browser to use the simple HTML UI.

**Endpoints**
- `GET /` — HTML UI (form to submit `TV`, `Radio`, `Newspaper`).
- `GET /health` — JSON health check; includes `model_loaded` boolean.
- `POST /predict` — Accepts JSON payload with numeric keys `TV`, `Radio`, `Newspaper` and returns `{ "prediction": <number> }`.
- `GET /metrics` — Prometheus metrics endpoint (if `prometheus-client` is installed).

Example `curl` requests

Health check:

```bash
curl http://localhost:8081/health
# -> {"status": "ok", "model_loaded": true}
```

Prediction:

```bash
curl -X POST http://localhost:8081/predict \
  -H "Content-Type: application/json" \
  -d '{"TV":150, "Radio":22, "Newspaper":12}'
# -> {"prediction": 13.5}
```

Notes & Troubleshooting
- If the model fails to load, `serve_flask.py` will print a warning and `/health` will show `model_loaded: false`. Ensure `advertising_sales_predictor_final_model.joblib` is present in the project root next to `serve_flask.py`.
- If `pip` cannot find exact pinned versions, try installing the nearest available versions (see example above) or upgrade `pip` with `python3 -m pip install --upgrade pip`.
- To change the listening port, edit the bottom of `serve_flask.py` or run with an alternative command (for production use a WSGI server like `gunicorn`):

```bash
gunicorn -b 0.0.0.0:8081 serve_flask:APP
```

Development Tips
- The UI in `templates/index.html` posts JSON to `/predict` using JavaScript — you can reuse that payload format in other clients.
- The training notebook `sales_prediction.ipynb` contains the preprocessing and model training steps used to create the saved model; re-train and re-save if you want to update the model.

Contact
- If you want, I can: run the install and start the server here, validate `/health` and `/predict`, or update the app to run on port 5000 instead — tell me which you prefer.
