from flask import Flask
from flask_cors import CORS

from routes.auth_routes import auth_bp
from routes.sentiment_routes import sentiment_bp
from routes.dashboard_routes import dashboard_bp
from routes.upload_routes import upload_bp

app = Flask(__name__)

CORS(app)

# Register routes
app.register_blueprint(auth_bp)

app.register_blueprint(sentiment_bp)

app.register_blueprint(dashboard_bp)

app.register_blueprint(upload_bp)

@app.route('/')

def home():

    return {

        'message': 'AI Sentiment Analysis Backend Running'
    }

if __name__ == '__main__':

    app.run(debug=True, use_reloader=False )