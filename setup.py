"""Setup and migration script for the healthcare triage system."""

import os
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from app.db.database import engine, SessionLocal, init_db
from app.models import (
    Patient, CallLog, SymptomRecord, HealthCenter, Alert, Analytics
)
from app.core.logger import logger


def create_tables():
    """Create all database tables."""
    logger.info("Creating database tables...")
    init_db()
    logger.info("Database tables created successfully")


def add_sample_health_centers():
    """Add sample health centers to database."""
    logger.info("Adding sample health centers...")
    
    db = SessionLocal()
    
    sample_centers = [
        {
            "name": "City General Hospital",
            "phone_number": "+919876543210",
            "email": "contact@cityhospital.com",
            "address": "123 Main Street",
            "city": "Springfield",
            "state": "State",
            "pincode": "12345",
            "latitude": 40.7128,
            "longitude": -74.0060,
            "specialties": "Emergency, General Medicine, Pediatrics",
            "ambulance_available": True,
            "operating_hours": "24/7",
            "contact_doctor": "Dr. John Smith"
        },
        {
            "name": "Primary Health Center - West",
            "phone_number": "+919876543211",
            "email": "pch.west@health.gov",
            "address": "456 West Road",
            "city": "Springfield",
            "state": "State",
            "pincode": "12346",
            "latitude": 40.7589,
            "longitude": -73.9851,
            "specialties": "General Medicine, OB-GYN",
            "ambulance_available": True,
            "operating_hours": "9AM-6PM",
            "contact_doctor": "Dr. Jane Doe"
        },
        {
            "name": "Rural Clinic - East",
            "phone_number": "+919876543212",
            "email": "clinic.east@health.gov",
            "address": "789 East Lane",
            "city": "Farmville",
            "state": "State",
            "pincode": "12347",
            "latitude": 40.6892,
            "longitude": -73.9760,
            "specialties": "General Medicine",
            "ambulance_available": False,
            "operating_hours": "10AM-5PM",
            "contact_doctor": "Dr. Mike Johnson"
        }
    ]
    
    try:
        for center_data in sample_centers:
            existing = db.query(HealthCenter).filter(
                HealthCenter.phone_number == center_data["phone_number"]
            ).first()
            
            if not existing:
                center = HealthCenter(**center_data)
                db.add(center)
        
        db.commit()
        logger.info(f"Added {len(sample_centers)} sample health centers")
    except Exception as e:
        logger.error(f"Error adding health centers: {str(e)}")
        db.rollback()
    finally:
        db.close()


def setup_ml_models():
    """Setup placeholder ML models directory."""
    logger.info("Setting up ML models directory...")
    
    models_dir = Path(__file__).parent / "backend" / "ml_models"
    models_dir.mkdir(exist_ok=True)
    
    # Create placeholder files
    (models_dir / ".gitkeep").touch()
    
    logger.info(f"ML models directory created at {models_dir}")


def main():
    """Run all setup tasks."""
    logger.info("Starting healthcare triage system setup...")
    
    try:
        create_tables()
        add_sample_health_centers()
        setup_ml_models()
        
        logger.info("✅ Setup completed successfully!")
        logger.info("Next steps:")
        logger.info("1. Configure .env file with API credentials")
        logger.info("2. Train/download ML models")
        logger.info("3. Run: python -m uvicorn app.main:app --host 0.0.0.0 --port 8000")
        
    except Exception as e:
        logger.error(f"Setup failed: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
