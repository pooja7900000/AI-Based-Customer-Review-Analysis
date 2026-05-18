from flask import Blueprint, request, jsonify

upload_bp = Blueprint(
    'upload_bp',
    __name__
)

@upload_bp.route('/upload', methods=['POST'])

def upload_file():

    file = request.files['file']

    return jsonify({

        'message': 'File Uploaded Successfully'
    })