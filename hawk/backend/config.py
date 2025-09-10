from flask import Flask, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import os
from datetime import timedelta

load_dotenv()

class Config:
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-change-in-production'
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-string'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    
    # MongoDB Configuration
    MONGODB_URI = os.getenv('MONGODB_URI') 
    MONGODB_DB = 'bomb_threat_db'
    
    # AI Model Configuration
    MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'bomb_threat_detection', 'models', 'bomb_detection_model.h5')
    TOKENIZER_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'bomb_threat_detection', 'models', 'tokenizer.pkl')
    MAX_SEQUENCE_LENGTH = 100
    
    # Alert System Configuration
    TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID') or 'your-twilio-account-sid'
    TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN') or 'your-twilio-auth-token'
    TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER') or '+1234567890'
    
    # Data Ingestion Configuration
    SCRAPING_INTERVAL_MINUTES = 5
    KEYWORDS = {
        'explosives': ['bomb', 'time bomb', 'ied', 'dynamite', 'explosive', 'c4', 'tnt', 'rdx', 'grenade', 'mine', 'nuclear'],
        'actions': ['planted', 'placed', 'rigged', 'wired', 'detonate', 'ignite', 'blow up', 'explode', 'blast', 'trigger'],
        'threats': ['kill', 'destroy', 'massacre', 'burn', 'eliminate', 'revenge', 'attack', 'threaten', 'terrorize'],
        'targets': ['school', 'college', 'university', 'airport', 'station', 'hospital', 'office', 'government building', 'bus', 'train'],
        'urgency': ['today', 'tomorrow', 'in 10 minutes', 'countdown', 'ticking', 'soon', 'immediately']
    }
    
    # CORS Configuration
    CORS_ORIGINS = ['http://localhost:3000', 'http://127.0.0.1:3000']
