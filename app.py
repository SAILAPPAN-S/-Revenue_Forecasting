from flask import Flask, render_template, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Directories
BASE_DIR = os.path.dirname(__file__)
UPLOADS_DIR = os.path.join(BASE_DIR, 'uploads')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

# Ensure directories exist
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)

# Copy default file if it exists
default_file = os.path.join(BASE_DIR, 'revenue_data.csv')
if os.path.exists(default_file) and not os.path.exists(os.path.join(UPLOADS_DIR, 'revenue_data.csv')):
    import shutil
    shutil.copy(default_file, os.path.join(UPLOADS_DIR, 'revenue_data.csv'))

ALLOWED_EXTENSIONS = {'csv'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Route to render the dashboard HTML
@app.route('/')
def dashboard():
    """Render the main dashboard page"""
    return render_template('dashboard.html')

# API endpoint to list all CSV files
@app.route('/api/files')
def list_files():
    """List all available CSV files"""
    try:
        files = []
        if os.path.exists(UPLOADS_DIR):
            for filename in os.listdir(UPLOADS_DIR):
                if filename.endswith('.csv'):
                    filepath = os.path.join(UPLOADS_DIR, filename)
                    stat = os.stat(filepath)
                    files.append({
                        'name': filename,
                        'size': stat.st_size,
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                    })
        return jsonify({'files': files})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# API endpoint to get data from a specific file
@app.route('/api/data/<filename>')
def get_data(filename):
    """Get CSV data from a specific file"""
    try:
        if not allowed_file(filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        filepath = os.path.join(UPLOADS_DIR, secure_filename(filename))
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        # Read CSV and return as JSON
        df = pd.read_csv(filepath)
        return jsonify({
            'filename': filename,
            'rows': len(df),
            'columns': list(df.columns),
            'data': df.to_dict(orient='records')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# API endpoint to serve CSV files directly
@app.route('/api/csv/<filename>')
def serve_csv(filename):
    """Serve raw CSV file"""
    try:
        if not allowed_file(filename):
            return jsonify({'error': 'Invalid file type'}), 400
        return send_from_directory(UPLOADS_DIR, secure_filename(filename))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# API endpoint to upload new CSV file
@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Upload a new CSV file"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only CSV files are allowed'}), 400
        
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOADS_DIR, filename)
        
        # Save the file
        file.save(filepath)
        
        # Validate CSV
        try:
            df = pd.read_csv(filepath)
            rows = len(df)
            columns = list(df.columns)
        except Exception as e:
            os.remove(filepath)  # Remove invalid file
            return jsonify({'error': f'Invalid CSV file: {str(e)}'}), 400
        
        return jsonify({
            'success': True,
            'filename': filename,
            'rows': rows,
            'columns': columns,
            'message': f'File uploaded successfully: {filename}'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# API endpoint to delete a file
@app.route('/api/delete/<filename>', methods=['DELETE'])
def delete_file(filename):
    """Delete a CSV file"""
    try:
        if not allowed_file(filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        filepath = os.path.join(UPLOADS_DIR, secure_filename(filename))
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        os.remove(filepath)
        return jsonify({'success': True, 'message': f'File deleted: {filename}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Health check endpoint
@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Revenue Forecasting API is running'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
