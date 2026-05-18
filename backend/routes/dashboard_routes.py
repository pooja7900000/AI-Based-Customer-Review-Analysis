from flask import Blueprint, jsonify

dashboard_bp = Blueprint(
    'dashboard_bp',
    __name__
)

@dashboard_bp.route('/dashboard-data')

def dashboard_data():

    data = {

        'total_reviews': 120,
        'positive': 80,
        'negative': 40
    }

    return jsonify(data)