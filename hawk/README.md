# HAWK - AI-Powered Bomb Threat Detection and Response System

A comprehensive full-stack web application that integrates AI models to identify, analyze, and manage potential bomb threats in real-time. The system features a public-facing threat detection interface and a secure dashboard for authorized response personnel.

## 🏗️ Ideal Project Structure

```
hawk/
├── README.md                          # Project documentation
├── LICENSE                            # Project license
├── .gitignore                         # Git ignore rules
├── .env.example                       # Environment variables template
├── docker-compose.yml                 # Docker orchestration
├── docker-compose.dev.yml             # Development environment
├── requirements.txt                   # Python dependencies (root level)
├── package.json                       # Node.js dependencies (root level)
├── start.sh                           # Unix startup script
├── start.bat                          # Windows startup script
│
├── docs/                              # Documentation
│   ├── API.md                         # API documentation
│   ├── DEPLOYMENT.md                  # Deployment guide
│   ├── DEVELOPMENT.md                 # Development setup
│   ├── SECURITY.md                    # Security guidelines
│   └── CONTRIBUTING.md                # Contribution guidelines
│
├── backend/                           # Flask Backend API
│   ├── app.py                         # Main Flask application
│   ├── config.py                      # Configuration settings
│   ├── requirements.txt               # Python dependencies
│   ├── .env.example                   # Environment variables
│   ├── run.py                         # Application entry point
│   │
│   ├── api/                           # API routes
│   │   ├── __init__.py
│   │   ├── auth.py                    # Authentication endpoints
│   │   ├── threats.py                 # Threat management endpoints
│   │   ├── users.py                   # User management endpoints
│   │   └── alerts.py                  # Alert system endpoints
│   │
│   ├── models/                        # Data models
│   │   ├── __init__.py
│   │   ├── user.py                    # User model
│   │   ├── threat.py                  # Threat model
│   │   ├── alert.py                   # Alert model
│   │   └── database.py                # Database connection
│   │
│   ├── services/                      # Business logic
│   │   ├── __init__.py
│   │   ├── ai_service.py              # AI model integration
│   │   ├── alert_service.py           # Alert system logic
│   │   ├── data_ingestion.py          # Data scraping service
│   │   └── auth_service.py            # Authentication logic
│   │
│   ├── utils/                         # Utility functions
│   │   ├── __init__.py
│   │   ├── validators.py              # Input validation
│   │   ├── helpers.py                 # Helper functions
│   │   └── decorators.py              # Custom decorators
│   │
│   ├── tests/                         # Backend tests
│   │   ├── __init__.py
│   │   ├── test_auth.py
│   │   ├── test_threats.py
│   │   ├── test_ai_service.py
│   │   └── conftest.py                # Test configuration
│   │
│   └── migrations/                    # Database migrations
│       ├── __init__.py
│       └── versions/
│
├── frontend/                          # React Frontend
│   ├── public/
│   │   ├── index.html
│   │   ├── favicon.ico
│   │   └── manifest.json
│   │
│   ├── src/
│   │   ├── index.js                   # Application entry point
│   │   ├── index.css                  # Global styles
│   │   ├── App.jsx                    # Main application component
│   │   │
│   │   ├── components/                # Reusable components
│   │   │   ├── common/
│   │   │   │   ├── Header.jsx
│   │   │   │   ├── Footer.jsx
│   │   │   │   ├── Loading.jsx
│   │   │   │   └── ErrorBoundary.jsx
│   │   │   ├── auth/
│   │   │   │   ├── LoginForm.jsx
│   │   │   │   ├── RegisterForm.jsx
│   │   │   │   └── OTPVerification.jsx
│   │   │   ├── threats/
│   │   │   │   ├── ThreatCard.jsx
│   │   │   │   ├── ThreatList.jsx
│   │   │   │   ├── ThreatForm.jsx
│   │   │   │   └── ThreatDetails.jsx
│   │   │   └── dashboard/
│   │   │       ├── Dashboard.jsx
│   │   │       ├── StatsPanel.jsx
│   │   │       └── AlertSettings.jsx
│   │   │
│   │   ├── pages/                     # Page components
│   │   │   ├── HomePage.jsx
│   │   │   ├── LoginPage.jsx
│   │   │   ├── DashboardPage.jsx
│   │   │   └── NotFoundPage.jsx
│   │   │
│   │   ├── hooks/                     # Custom React hooks
│   │   │   ├── useAuth.js
│   │   │   ├── useThreats.js
│   │   │   └── useAlerts.js
│   │   │
│   │   ├── services/                  # API services
│   │   │   ├── api.js                 # Base API configuration
│   │   │   ├── authService.js
│   │   │   ├── threatService.js
│   │   │   └── alertService.js
│   │   │
│   │   ├── context/                   # React Context
│   │   │   ├── AuthContext.js
│   │   │   └── ThreatContext.js
│   │   │
│   │   ├── utils/                     # Utility functions
│   │   │   ├── constants.js
│   │   │   ├── helpers.js
│   │   │   └── validators.js
│   │   │
│   │   └── styles/                    # Styling
│   │       ├── globals.css
│   │       ├── components.css
│   │       └── themes/
│   │           ├── cyberpunk.css
│   │           └── dark.css
│   │
│   ├── package.json
│   ├── package-lock.json
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── .env.example
│
├── ai_models/                         # AI/ML Models and Data
│   ├── bomb_threat_detection/
│   │   ├── models/
│   │   │   ├── bomb_detection_model.h5
│   │   │   ├── tokenizer.pkl
│   │   │   └── model_metadata.json
│   │   ├── data/
│   │   │   ├── training/
│   │   │   ├── validation/
│   │   │   └── synthetic_complex_bomb_threats.csv
│   │   ├── notebooks/
│   │   │   ├── experiments.ipynb
│   │   │   ├── prediction.ipynb
│   │   │   └── model_training.ipynb
│   │   ├── src/
│   │   │   ├── model_loader.py
│   │   │   ├── preprocessor.py
│   │   │   └── predictor.py
│   │   ├── requirements.txt
│   │   └── README.md
│   │
│   └── shared/                        # Shared AI utilities
│       ├── __init__.py
│       ├── model_interface.py
│       └── prediction_utils.py
│
├── infrastructure/                    # Infrastructure as Code
│   ├── docker/
│   │   ├── Dockerfile.backend
│   │   ├── Dockerfile.frontend
│   │   └── Dockerfile.nginx
│   │
│   ├── kubernetes/                    # K8s manifests
│   │   ├── namespace.yaml
│   │   ├── backend-deployment.yaml
│   │   ├── frontend-deployment.yaml
│   │   └── ingress.yaml
│   │
│   └── terraform/                     # Infrastructure provisioning
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
│
├── scripts/                           # Utility scripts
│   ├── setup.sh                       # Initial setup script
│   ├── deploy.sh                      # Deployment script
│   ├── backup.sh                      # Database backup script
│   └── migrate.py                     # Database migration script
│
├── monitoring/                        # Monitoring and logging
│   ├── prometheus/
│   │   └── prometheus.yml
│   ├── grafana/
│   │   └── dashboards/
│   └── logs/
│       ├── .gitkeep
│       └── logrotate.conf
│
└── legacy/                            # Legacy components (to be refactored)
    ├── hawk/
    │   ├── acm/                       # Legacy ACM component
    │   └── bomb_threat_detection/     # Legacy detection app
    └── README.md                      # Legacy documentation
```

## 🚀 Key Features

- **Real-time Threat Detection**: AI-powered analysis of messages for potential bomb threats
- **Multi-source Data Ingestion**: Automated monitoring of Twitter, Telegram, Email, and other channels
- **Secure Dashboard**: Protected interface for response personnel with threat management
- **Alert System**: SMS and voice call notifications for high-priority threats
- **User Authentication**: JWT-based authentication with OTP verification
- **Modern UI**: Cyberpunk-themed interface with real-time updates

## 🏗️ Architecture Overview

### Backend (Flask)
- **Modular Structure**: Organized into API routes, services, models, and utilities
- **Service Layer**: Business logic separated from API endpoints
- **Database Models**: MongoDB integration with proper data modeling
- **Authentication**: JWT-based auth with OTP verification
- **AI Integration**: Modular AI service for threat detection

### Frontend (React)
- **Component-Based**: Reusable components organized by feature
- **Custom Hooks**: Encapsulated logic for API interactions
- **Context Management**: Global state management for auth and threats
- **Service Layer**: Centralized API communication
- **Responsive Design**: Mobile-friendly cyberpunk interface

### AI/ML Models
- **Dedicated Directory**: Separate organization for AI models and data
- **Model Management**: Versioned models with metadata
- **Training Data**: Organized datasets for model training
- **Notebooks**: Jupyter notebooks for experimentation

## 🛠️ Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB
- Git

### Development Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd hawk
   ```

2. **Run the setup script**:
   ```bash
   chmod +x scripts/setup.sh
   ./scripts/setup.sh
   ```

3. **Start the development environment**:
   ```bash
   # Using Docker Compose (recommended)
   docker-compose -f docker-compose.dev.yml up

   # Or manually
   ./start.sh
   ```

### Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
python run.py
```

#### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
# Edit .env with your configuration
npm start
```

## 📡 API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/verify-otp` - Verify phone number OTP
- `POST /api/auth/refresh` - Refresh JWT token

### Threat Management
- `POST /api/threats/predict` - Manual threat prediction
- `GET /api/threats` - Get all threats (protected)
- `GET /api/threats/:id` - Get specific threat (protected)
- `PUT /api/threats/:id/status` - Update threat status (protected)
- `DELETE /api/threats/:id` - Delete threat (protected)

### User Management
- `GET /api/users/profile` - Get user profile (protected)
- `PUT /api/users/profile` - Update user profile (protected)
- `PUT /api/users/alerts` - Update alert preferences (protected)

### Alert System
- `GET /api/alerts` - Get alert history (protected)
- `POST /api/alerts/test` - Send test alert (protected)

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```env
# Database
MONGODB_URI=mongodb://localhost:27017/bomb_threat_db

# Authentication
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
JWT_ACCESS_TOKEN_EXPIRES=3600

# AI Models
AI_MODEL_PATH=../ai_models/bomb_threat_detection/models/bomb_detection_model.h5
TOKENIZER_PATH=../ai_models/bomb_threat_detection/models/tokenizer.pkl

# Twilio (Alerts)
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
TWILIO_PHONE_NUMBER=your-twilio-number

# Data Ingestion
SCRAPING_INTERVAL=300
KEYWORDS=bomb,threat,explosive,attack
```

#### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_WS_URL=ws://localhost:5000/ws
```

## 🎯 Usage

### Public Interface
1. Visit the landing page
2. Click "Start Tracking" to access the chat interface
3. Enter messages for AI threat analysis
4. View real-time predictions and confidence scores

### Response Personnel Dashboard
1. Click "Login" on the landing page
2. Register with name, email, password, and phone number
3. Verify phone number with OTP
4. Access the secure dashboard with:
   - Real-time threat monitoring
   - Status management
   - Alert preferences
   - User profile management

## 🔍 AI Model Integration

The system integrates with the bomb threat detection model:
- **Model Path**: `ai_models/bomb_threat_detection/models/bomb_detection_model.h5`
- **Tokenizer**: `ai_models/bomb_threat_detection/models/tokenizer.pkl`
- **Fallback**: Keyword-based detection if model unavailable
- **Features**: Confidence scoring, severity classification, datetime extraction

## 📊 Data Flow

1. **Data Ingestion**: Automated scraping every 5 minutes
2. **AI Processing**: Real-time threat analysis
3. **Database Storage**: MongoDB document storage
4. **Alert Triggering**: SMS/call alerts for high-priority threats
5. **Dashboard Updates**: Real-time UI updates via polling

## 🚨 Alert System

### SMS Alerts
- Triggered for all detected threats
- Includes threat details and location
- Configurable per user

### Voice Calls
- Triggered for threats with imminent attack times (< 24 hours)
- Automated voice script with threat details
- Configurable per user

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **OTP Verification**: Phone number verification for registration
- **Protected Routes**: Dashboard access requires authentication
- **Input Validation**: Server-side validation for all inputs
- **CORS Configuration**: Controlled cross-origin requests
- **Rate Limiting**: API rate limiting for security

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -m pytest tests/ -v
```

### Frontend Testing
```bash
cd frontend
npm test
```

### Integration Testing
```bash
# Run full test suite
./scripts/test.sh
```

## 📈 Performance

- **Real-time Processing**: < 2 second response time
- **Scalable Architecture**: MongoDB for data storage
- **Efficient Polling**: 30-second dashboard updates
- **Background Processing**: Separate threads for data ingestion
- **Caching**: Redis for session and data caching

## 🚀 Deployment

### Docker Deployment
```bash
docker-compose up -d
```

### Kubernetes Deployment
```bash
kubectl apply -f infrastructure/kubernetes/
```

### Manual Deployment
```bash
./scripts/deploy.sh
```

## 🔮 Future Enhancements

- **WebSocket Integration**: Real-time bidirectional communication
- **Advanced AI Models**: Multi-model ensemble predictions
- **Geographic Mapping**: Threat location visualization
- **Mobile App**: Native mobile application
- **Microservices**: Break down into microservices architecture
- **Machine Learning Pipeline**: Automated model retraining
- **Advanced Analytics**: Threat pattern analysis and reporting

## 📝 Development Guidelines

### Code Style
- **Backend**: Follow PEP 8 Python style guide
- **Frontend**: Use ESLint and Prettier for code formatting
- **Commits**: Use conventional commit messages

### Git Workflow
1. Create feature branch from `main`
2. Make changes with proper tests
3. Create pull request for review
4. Merge after approval

### Documentation
- Update API documentation for new endpoints
- Add JSDoc comments for complex functions
- Keep README updated with new features

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation in `docs/` directory

## 📄 License

This project is developed for educational and demonstration purposes.

---

**⚠️ Disclaimer**: This system is designed for educational and demonstration purposes. In production environments, ensure proper security measures, compliance with local regulations, and integration with appropriate law enforcement systems.