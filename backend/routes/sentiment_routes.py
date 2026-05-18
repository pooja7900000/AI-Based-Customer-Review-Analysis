from flask import Blueprint, request, jsonify

import joblib

from utils.preprocess import clean_text

sentiment_bp = Blueprint(
    'sentiment_bp',
    __name__
)

# Load model
model = joblib.load(
    'saved_model/sentiment_model.pkl'
)

vectorizer = joblib.load(
    'vectorizer/tfidf_vectorizer.pkl'
)

@sentiment_bp.route('/predict', methods=['POST'])

def predict_sentiment():

    data = request.get_json()

    review = data['review']

    cleaned = clean_text(review)

    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)

    return jsonify({

        'sentiment': prediction[0]
    })