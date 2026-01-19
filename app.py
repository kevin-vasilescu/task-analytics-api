from flask import Flask, jsonify
from flask_cors import CORS
from routes.tasks import tasks_bp
from routes.analytics import analytics_bp
import os

app = Flask(__name__)
CORS(app)

# Configuration
app.config['DATABASE'] = 'tasks.db'
app.config['JSON_SORT_KEYS'] = False

# Register blueprints
app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
app.register_blueprint(analytics_bp, url_prefix='/api/analytics')

@app.route('/')
def index():
    return jsonify({
        'message': 'Task Analytics API',
        'version': '1.0.0',
        'endpoints': {
            'tasks': '/api/tasks',
            'analytics': '/api/analytics'
        }
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'database': 'connected'})

if __name__ == '__main__':
    # Ensure database exists
    if not os.path.exists(app.config['DATABASE']):
        print("Database not found. Please run 'python init_db.py' first.")
    else:
        app.run(debug=True, host='0.0.0.0', port=5000)