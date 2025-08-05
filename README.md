# Lavangam Backend

A comprehensive backend system for the Lavangam platform, providing APIs for procurement data scraping, analytics, and dashboard services.

## 🚀 Features

- **Multi-Source Scraping**: AP, GEM, eProcurement, and IREPS data extraction
- **Unified API**: Centralized API endpoints for all services
- **Database Operations**: MySQL and SQLite support with automated operations
- **Analytics Dashboard**: Real-time analytics and metrics
- **Admin Metrics**: System monitoring and usage statistics
- **Job Queue Management**: Background job processing
- **Export Services**: Data export functionality

## 📁 Project Structure

```
lavangam-backend/
├── main.py                 # Main unified API server
├── unified_api.py          # Unified API endpoints
├── eproc_server.py         # eProcurement server
├── dashboard_api.py        # Dashboard analytics API
├── admin_metrics_api.py    # Admin metrics and monitoring
├── analytics_api.py        # Analytics and reporting
├── database_operations.py  # Database operations
├── scrapers/              # Web scraping modules
├── outputs/               # Generated outputs
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- MySQL (optional, for production)
- Node.js (for some utilities)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/lavangam-backend.git
   cd lavangam-backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Node.js dependencies** (if needed)
   ```bash
   npm install
   ```

4. **Configure environment**
   - Copy `config.py` and modify as needed
   - Set up database connections
   - Configure API keys and credentials

## 🚀 Quick Start

### Start the main API server
```bash
python main.py
```

### Start individual services
```bash
# eProcurement server
python eproc_server.py

# Dashboard API
python dashboard_api.py

# Admin metrics
python admin_metrics_api.py

# Analytics API
python analytics_api.py
```

### Using batch files (Windows)
```bash
start_server.bat
start_dashboard_services.bat
start_admin_metrics.bat
```

## 📊 API Endpoints

### Main API (`main.py`)
- `GET /` - Health check
- `GET /api/status` - System status
- `POST /api/scrape` - Trigger scraping
- `GET /api/data` - Get scraped data

### Dashboard API (`dashboard_api.py`)
- `GET /dashboard/metrics` - Dashboard metrics
- `GET /dashboard/analytics` - Analytics data
- `POST /dashboard/export` - Export data

### Admin Metrics (`admin_metrics_api.py`)
- `GET /admin/system-usage` - System usage stats
- `GET /admin/job-queue` - Job queue status
- `GET /admin/database-size` - Database size info

## 🗄️ Database Setup

### MySQL Setup
```bash
# Create database
mysql -u root -p
CREATE DATABASE lavangam;
USE lavangam;

# Run setup scripts
python setup_analytics_db.py
```

### SQLite Setup
```bash
# Database will be created automatically
python database_operations.py
```

## 🔧 Configuration

### Environment Variables
```bash
# Database
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=lavangam

# API Keys
API_KEY=your_api_key
SECRET_KEY=your_secret_key

# Scraping Settings
SCRAPER_TIMEOUT=30
MAX_RETRIES=3
```

### Config File (`config.py`)
```python
# Database configuration
DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'lavangam'
}

# API configuration
API_CONFIG = {
    'host': '0.0.0.0',
    'port': 5000,
    'debug': False
}
```

## 📈 Monitoring

### System Metrics
- Database size monitoring
- Job queue status
- API response times
- Error rates

### Logs
- Application logs in `logs/` directory
- Error tracking and debugging
- Performance monitoring

## 🚀 Deployment

### Local Development
```bash
python main.py
```

### Production Deployment
```bash
# Using Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 main:app

# Using Docker
docker build -t lavangam-backend .
docker run -p 5000:5000 lavangam-backend
```

### AWS Deployment
```bash
# Deploy to EC2
./deploy.ps1

# Deploy to Elastic Beanstalk
eb deploy
```

## 🧪 Testing

### Run Tests
```bash
# Test database connection
python test_db_connection.py

# Test API endpoints
python test_backend.py

# Test scraping
python test_real_data.py
```

## 📝 API Documentation

### Authentication
Most endpoints require API key authentication:
```
Authorization: Bearer YOUR_API_KEY
```

### Response Format
```json
{
    "status": "success",
    "data": {...},
    "message": "Operation completed successfully"
}
```

### Error Handling
```json
{
    "status": "error",
    "error": "Error description",
    "code": 400
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review troubleshooting guides

## 🔄 Updates

- **v1.0.0**: Initial release with basic scraping
- **v1.1.0**: Added dashboard and analytics
- **v1.2.0**: Enhanced admin metrics and monitoring
- **v1.3.0**: Improved job queue and export features

---

**Built with ❤️ for the Lavangam platform**