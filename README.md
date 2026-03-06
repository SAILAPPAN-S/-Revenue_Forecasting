# Revenue Forecasting Dashboard

A dynamic Flask-based revenue forecasting dashboard with file upload capabilities.

## Features

### Dynamic File Management
- **Upload CSV Files**: Users can upload their own revenue data CSV files
- **File Selector**: Dropdown menu to switch between different uploaded files
- **Real-time Loading**: Data loads dynamically without restarting the server
- **File Management**: Easy switching between multiple revenue datasets

### API Endpoints

#### Dashboard
- `GET /` - Main dashboard interface

#### File Management
- `GET /api/files` - List all available CSV files
- `POST /api/upload` - Upload a new CSV file
- `DELETE /api/delete/<filename>` - Delete a CSV file

#### Data Access
- `GET /api/data/<filename>` - Get data from a specific file (JSON)
- `GET /api/csv/<filename>` - Download raw CSV file
- `GET /api/health` - Health check endpoint

## Usage

### Starting the Server
```bash
python3 app.py
```
Server runs on: `http://localhost:5001`

### Uploading New Data

1. **Via Dashboard UI**: 
   - Click the "📁 Upload CSV" button in the header
   - Select your CSV file
   - File will be uploaded and automatically loaded

2. **Via API**:
   ```bash
   curl -X POST -F "file=@your_data.csv" http://localhost:5001/api/upload
   ```

### CSV File Format

Your CSV file should contain columns like:
- `month` - Date in YYYY-MM-DD or similar format
- `company` - Company name
- `deals` - Number of deals closed
- `deal_size` - Average deal size
- `mktg_spend` - Marketing spend
- `churn` - Churn count
- `revenue` - Total revenue

### Switching Between Files

Use the dropdown menu in the dashboard header to switch between different uploaded CSV files. The dashboard will automatically reload with the selected file's data.

## Directory Structure

```
Revenue_Forecasting/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── uploads/               # Uploaded CSV files (created automatically)
│   └── revenue_data.csv   # Default data file
├── templates/             # HTML templates
│   └── dashboard.html     # Main dashboard
└── README.md             # This file
```

## Requirements

- Python 3.7+
- Flask 3.0.0
- pandas 2.1.4+

Install dependencies:
```bash
pip install -r requirements.txt
```

## Features Highlights

✅ Dynamic file uploads  
✅ Multiple CSV file support  
✅ No server restart needed  
✅ RESTful API  
✅ Real-time data switching  
✅ Automatic file validation  
✅ File size and metadata display  

## Development

The server runs in debug mode with auto-reload enabled. Any changes to Python files will automatically restart the server.
