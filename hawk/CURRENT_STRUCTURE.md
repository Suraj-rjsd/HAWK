# HAWK - Current Project Structure Documentation

This document describes the **actual current structure** of the HAWK Bomb Threat Analyzer project as it exists today. This is different from the ideal structure outlined in the main README.md file.

## 📁 Current Project Structure

```
hawk/                                    # Root project directory
├── README.md                           # Main project documentation (ideal structure)
├── CURRENT_STRUCTURE.md                # This file - current structure documentation          
├── start.sh                            # Unix startup script
├── start.bat                           # Windows startup script
├── .venv/                              # Python virtual environment (root level)
│
├── backend/                            # Flask Backend API
│   ├── __pycache__/                    # Python bytecode cache
│   ├── venv/                           # Backend-specific virtual environment
│   │   ├── Include/
│   │   ├── Lib/
│   │   │   └── site-packages/          # Python packages
│   │   ├── pyvenv.cfg
│   │   └── Scripts/                    # Virtual environment scripts
│   │       ├── activate
│   │       ├── activate.bat
│   │       ├── activate.fish
│   │       ├── Activate.ps1
│   │       ├── deactivate.bat
│   │       ├── dotenv.exe
│   │       ├── f2py.exe
│   │       ├── flask.exe
│   │       ├── import_pb_to_tensorboard.exe
│   │       ├── markdown_py.exe
│   │       ├── markdown-it.exe
│   │       ├── normalizer.exe
│   │       ├── numpy-config.exe
│   │       ├── pip.exe
│   │       ├── pip3.13.exe
│   │       ├── pip3.exe
│   │       ├── pygmentize.exe
│   │       ├── python.exe
│   │       ├── pythonw.exe
│   │       ├── saved_model_cli.exe
│   │       ├── tensorboard.exe
│   │       ├── tf_upgrade_v2.exe
│   │       ├── tflite_convert.exe
│   │       ├── toco.exe
│   │       └── wheel.exe
│   │
│   ├── ai_interface.py                 # AI model integration and threat prediction
│   ├── alert_system.py                 # SMS and voice call alert functionality
│   ├── app.py                          # Main Flask application with all API endpoints
│   ├── auth.py                         # User authentication and OTP logic
│   ├── check_data.py                   # Data validation utilities
│   ├── config.py                       # Configuration variables and settings
│   ├── data_ingestion.py               # Automated data scraping and monitoring
│   ├── models.py                       # MongoDB connection and data models
│   ├── requirements.txt                # Python dependencies
│   ├── setup_twilio.py                 # Twilio configuration setup
│   ├── test_setup.py                   # Setup testing utilities
│   ├── test_twilio.py                  # Twilio functionality testing
│   └── env.example                     # Environment variables template
│
├── frontend/                           # React Frontend
│   ├── node_modules/                   # Node.js dependencies
│   ├── public/
│   │   └── index.html                  # Main HTML template
│   ├── src/
│   │   ├── App.jsx                     # Main React component (single file)
│   │   ├── index.css                   # Global styles
│   │   └── index.js                    # React application entry point
│   ├── package.json                    # Node.js dependencies and scripts
│   ├── package-lock.json               # Dependency lock file
│   └── tailwind.config.js              # TailwindCSS configuration
│
└── hawk/                               # Legacy/Additional Components
    ├── acm/                            # ACM (Association for Computing Machinery) Component
    │   ├── index.html                  # ACM landing page
    │   ├── package.json                # ACM component dependencies
    │   ├── package-lock.json           # ACM dependency lock file
    │   ├── README.md                   # ACM component documentation
    │   ├── script.js                   # ACM JavaScript functionality
    │   └── styles.css                  # ACM component styling
    │
    └── bomb_threat_detection/          # Original AI Model Implementation
        ├── app/                        # Flask app for model serving
        │   ├── app.py                  # Flask application for model API
        │   ├── static/
        │   │   └── style.css           # Model app styling
        │   └── templates/
        │       └── index.html          # Model app HTML template
        │
        ├── models/                     # AI/ML Model Files
        │   ├── bomb_detection_model.h5 # Trained Keras model
        │   └── tokenizer.pkl           # Text tokenizer for preprocessing
        │
        ├── src/                        # Jupyter Notebooks and Data
        │   ├── experiments.ipynb       # Model experimentation notebook
        │   ├── prediction.ipynb        # Prediction testing notebook
        │   └── synthetic_complex_bomb_threats.csv # Training/test data
        │
        ├── README.md                   # Model documentation
        └── requirements.txt            # Model-specific dependencies
```

## 🏗️ Architecture Overview

### **Current Structure Analysis**

The project currently has a **hybrid structure** that combines:

1. **Main Application** (`backend/` + `frontend/`)
   - Modern Flask backend with comprehensive API
   - React frontend with single-file component architecture
   - Integrated AI threat detection system

2. **Legacy Components** (`hawk/` directory)
   - Original bomb threat detection model implementation
   - ACM component (appears to be a separate landing page)
   - Standalone Flask app for model serving

### **Backend Structure** (`backend/`)

The backend follows a **monolithic Flask structure** with all functionality in individual Python files:

- **`app.py`**: Main Flask application with all API endpoints (287+ lines)
- **`config.py`**: Configuration management
- **`models.py`**: MongoDB integration and data models
- **`auth.py`**: JWT authentication and OTP verification
- **`ai_interface.py`**: AI model integration for threat prediction
- **`alert_system.py`**: Twilio SMS/voice alert system
- **`data_ingestion.py`**: Automated data scraping from various sources
- **`check_data.py`**: Data validation utilities
- **`setup_twilio.py`** & **`test_twilio.py`**: Twilio configuration and testing

### **Frontend Structure** (`frontend/`)

The frontend uses a **simplified React structure**:

- **Single Component Architecture**: All UI components in `App.jsx`
- **TailwindCSS**: Modern styling framework
- **Minimal Structure**: Only essential files for React application
- **No Component Separation**: All functionality in one main component

### **Legacy Components** (`hawk/`)

#### **ACM Component** (`hawk/acm/`)
- **Purpose**: Cybersecurity-themed landing page
- **Technology**: Vanilla HTML, CSS, JavaScript
- **Features**: Cyberpunk design, animations, responsive layout
- **Status**: Standalone component, not integrated with main app

#### **Bomb Threat Detection** (`hawk/bomb_threat_detection/`)
- **Purpose**: Original AI model implementation
- **Technology**: Flask app + Keras model
- **Features**: Model serving API, Jupyter notebooks, training data
- **Status**: Legacy implementation, partially integrated with main backend

## 🔧 Current Technology Stack

### **Backend Technologies**
- **Flask**: Web framework
- **MongoDB**: Database with PyMongo
- **JWT**: Authentication tokens
- **Twilio**: SMS and voice alerts
- **TensorFlow/Keras**: AI model integration
- **Threading**: Background data ingestion
- **CORS**: Cross-origin resource sharing

### **Frontend Technologies**
- **React 18.2.0**: UI framework
- **TailwindCSS 3.3.0**: Styling framework
- **Axios 1.5.0**: HTTP client
- **React Scripts 5.0.1**: Build tools

### **AI/ML Technologies**
- **Keras**: Deep learning model
- **Pickle**: Model serialization
- **Pandas**: Data processing
- **NumPy**: Numerical computing

## 📊 Current Data Flow

1. **Data Ingestion**: Background thread scrapes data every 5 minutes
2. **AI Processing**: Real-time threat analysis using Keras model
3. **Database Storage**: MongoDB stores threats, users, and alerts
4. **API Endpoints**: Flask serves REST API for frontend
5. **Real-time Updates**: Frontend polls backend every 30 seconds
6. **Alert System**: Twilio sends SMS/calls for high-priority threats

## 🚀 Current Startup Process

### **Development Mode**
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py

# Frontend
cd frontend
npm install
npm start
```

### **Production Mode**
```bash
# Using provided scripts
./start.sh    # Unix
start.bat     # Windows
```

## 🔍 Current API Endpoints

### **Authentication**
- `POST /api/register` - User registration
- `POST /api/login` - User login
- `POST /api/verify-otp` - OTP verification

### **Threat Management**
- `POST /api/predict-manual` - Manual threat prediction
- `GET /api/threats` - Get all threats (protected)
- `PUT /api/threats/<id>/status` - Update threat status (protected)

### **User Management**
- `GET /api/user/profile` - Get user profile (protected)
- `PUT /api/alerts/toggle` - Update alert preferences (protected)

## ⚠️ Current Structure Issues

### **1. Nested Directory Confusion**
- **Problem**: `hawk/hawk/` creates confusing nested structure
- **Impact**: Makes navigation and understanding difficult
- **Solution**: Flatten the structure or rename directories

### **2. Monolithic Backend**
- **Problem**: All API logic in single `app.py` file (287+ lines)
- **Impact**: Difficult to maintain and scale
- **Solution**: Split into modular API routes and services

### **3. Single-File Frontend**
- **Problem**: All React components in one `App.jsx` file
- **Impact**: Poor maintainability and code organization
- **Solution**: Split into separate component files

### **4. Duplicate Virtual Environments**
- **Problem**: Virtual environments in both root and backend directories
- **Impact**: Confusion about which environment to use
- **Solution**: Use single virtual environment at root level

### **5. Legacy Component Integration**
- **Problem**: ACM and bomb_threat_detection components not integrated
- **Impact**: Unused code and confusion about project structure
- **Solution**: Integrate or remove legacy components

### **6. Mixed Responsibilities**
- **Problem**: Backend handles both API and AI model logic
- **Impact**: Tight coupling and difficult testing
- **Solution**: Separate AI service layer

## 🎯 Migration Path to Ideal Structure

### **Phase 1: Immediate Cleanup**
1. Remove duplicate virtual environments
2. Flatten nested `hawk/` directory structure
3. Consolidate AI model files into dedicated directory

### **Phase 2: Backend Refactoring**
1. Split `app.py` into modular API routes
2. Create service layer for business logic
3. Separate AI model integration into dedicated service

### **Phase 3: Frontend Refactoring**
1. Split `App.jsx` into component files
2. Create custom hooks for API interactions
3. Implement proper state management

### **Phase 4: Integration**
1. Integrate or remove legacy components
2. Implement proper testing structure
3. Add monitoring and logging

## 📈 Current Performance Characteristics

- **Backend Response Time**: < 2 seconds for threat prediction
- **Frontend Update Frequency**: 30-second polling
- **Data Ingestion**: 5-minute intervals
- **Database**: MongoDB with basic indexing
- **Caching**: None implemented
- **Load Balancing**: Not implemented

## 🔒 Current Security Implementation

- **Authentication**: JWT tokens with 1-hour expiration
- **OTP Verification**: Phone number verification for registration
- **CORS**: Configured for specific origins
- **Input Validation**: Basic server-side validation
- **Rate Limiting**: Not implemented
- **HTTPS**: Not enforced

## 📝 Current Documentation Status

- **Main README**: Comprehensive ideal structure documentation
- **Current Structure**: This document
- **Twilio Setup**: Detailed SMS/voice configuration guide
- **ACM Component**: Component-specific documentation
- **AI Model**: Basic model documentation
- **API Documentation**: Not formally documented
- **Deployment Guide**: Basic startup scripts only

## 🚀 Next Steps for Improvement

1. **Immediate**: Address nested directory structure
2. **Short-term**: Refactor monolithic backend and frontend
3. **Medium-term**: Implement proper testing and monitoring
4. **Long-term**: Migrate to ideal structure with microservices

---

**Note**: This document represents the current state of the project as of the last update. For the ideal structure and future roadmap, refer to the main `README.md` file.
