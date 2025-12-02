from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import pandas as pd
import io
import time

app = Flask(__name__)
CORS(app)

# ✅ Added: Root Route to prevent 404 on GET /
@app.route('/', methods=['GET'])
def home():
    return jsonify(message="Backend running successfully"), 200

DATASTORE = {}

def cleandataframe(df):
    df = df.copy()
    df.drop_duplicates(inplace=True)
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
    return df

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    if not file:
        return jsonify(error="No file uploaded"), 400

    fname = file.filename.lower()

    if fname.endswith('.csv'):
        df = pd.read_csv(file)
    elif fname.endswith('.json'):
        df = pd.read_json(file)
    elif fname.endswith(('.xls', '.xlsx')):
        df = pd.read_excel(file)
    else:
        return jsonify(error="Unsupported file type"), 400

    df = cleandataframe(df)
    dataset_id = str(int(time.time() * 1000))
    DATASTORE[dataset_id] = df

    return jsonify(datasetid=dataset_id, rows=len(df))

@app.route('/datasets/<dataset_id>/query', methods=['POST'])
def query(dataset_id):
    df = DATASTORE.get(dataset_id)
    if df is None:
        return jsonify(error="Dataset not found"), 404

    limit = request.json.get('limit', 100)
    return jsonify(rows=df.head(limit).to_dict(orient='records'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
