# Healthcare Triage System - Quick Start Guide

## Prerequisites

- Python 3.9+
- PostgreSQL 13+
- Redis 6+
- Docker & Docker Compose (optional)
- Twilio account (for phone integration)
- OpenAI API key (for Whisper speech-to-text)

## Installation & Setup

### 1. Clone and Setup Virtual Environment

```bash
cd healthcare-triage-system/backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your credentials:
# - Database URL
# - Twilio credentials
# - OpenAI API key
# - etc.
```

### 4. Initialize Database

```bash
python setup.py
```

### 5. Run Backend Server

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Docker Deployment

### Using Docker Compose

```bash
cd deployment/docker
docker-compose up -d
```

Services:
- Backend: http://localhost:8000
- Database Admin: http://localhost:8080

### View Logs

```bash
docker-compose logs -f backend
```

## Example API Usage

### 1. Create a Patient

```bash
curl -X POST "http://localhost:8000/api/v1/patients/" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+919876543210",
    "name": "John Doe",
    "age": 35,
    "gender": "male",
    "preferred_language": "en"
  }'
```

### 2. Initiate a Call

```bash
curl -X POST "http://localhost:8000/api/v1/calls/initiate" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+919876543210",
    "language": "en"
  }'
```

### 3. Process Call with Audio

```bash
curl -X POST "http://localhost:8000/api/v1/calls/process" \
  -F "audio=@path/to/audio.wav" \
  -F "patient_id=1" \
  -F "call_sid=CA123456789" \
  -F "phone_number=+919876543210" \
  -F "language=en" \
  -F "patient_age=35"
```

### 4. Get Analytics Summary

```bash
curl "http://localhost:8000/api/v1/analytics/summary?days=7"
```

### 5. Register Health Center

```bash
curl -X POST "http://localhost:8000/api/v1/health-centers/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "City General Hospital",
    "phone_number": "+919876543210",
    "address": "123 Main St",
    "city": "Springfield",
    "state": "State",
    "pincode": "12345",
    "latitude": 40.7128,
    "longitude": -74.0060,
    "specialties": "Emergency,General Medicine"
  }'
```

## Testing

```bash
# Run unit tests
pytest backend/tests/ -v

# Run specific test file
pytest backend/tests/test_system.py::TestPatients::test_create_patient -v
```

## Project Structure

```
healthcare-triage-system/
├── backend/                          # FastAPI backend
│   ├── app/
│   │   ├── api/                     # API endpoints
│   │   │   ├── patients.py
│   │   │   ├── calls.py
│   │   │   ├── alerts.py
│   │   │   ├── health_centers.py
│   │   │   ├── analytics.py
│   │   │   └── webhooks.py
│   │   ├── core/                    # Core configurations
│   │   │   ├── config.py            # Settings
│   │   │   └── logger.py            # Logging
│   │   ├── db/                      # Database
│   │   │   ├── base.py
│   │   │   └── database.py
│   │   ├── models/                  # SQLAlchemy models
│   │   │   ├── patient.py
│   │   │   ├── call_log.py
│   │   │   ├── symptom_record.py
│   │   │   ├── health_center.py
│   │   │   ├── alert.py
│   │   │   └── analytics.py
│   │   ├── schemas/                 # Pydantic schemas
│   │   │   └── __init__.py
│   │   ├── services/                # Business logic
│   │   │   ├── asr_service.py       # Speech-to-text
│   │   │   ├── nlp_service.py       # Symptom extraction
│   │   │   ├── risk_predictor.py    # Risk scoring
│   │   │   └── call_flow_service.py # Call orchestration
│   │   ├── integrations/            # External integrations
│   │   │   └── twilio_service.py    # Twilio integration
│   │   ├── utils/                   # Helper functions
│   │   │   └── helpers.py
│   │   ├── tasks.py                 # Celery async tasks
│   │   └── main.py                  # FastAPI app entry
│   ├── tests/                       # Unit tests
│   ├── ml_models/                   # ML models directory
│   ├── requirements.txt
│   ├── .env.example
│   └── setup.py
│
├── deployment/
│   ├── docker/
│   │   ├── Dockerfile
│   │   └── docker-compose.yml
│   └── kubernetes/
│       └── (Coming soon)
│
├── frontend/                         # (Coming soon)
├── docs/                            # Documentation
├── README.md
└── QUICK_START.md

```

## Call Flow Example

User calls → Twilio IVR → Greeting (English/Hindi) → Record symptoms → 
Speech-to-text (Whisper) → NLP extraction (spaCy) → Disease prediction → 
Risk scoring (ML) → Generate recommendations → High-risk? → 
Send SMS + Forward to health center → End call

## Monitoring & Logging

- Logs are in `backend/logs/app.log`
- View in real-time:
  ```bash
  tail -f backend/logs/app.log
  ```

- Access Swagger UI at `http://localhost:8000/docs`
- Check health: `curl http://localhost:8000/health`

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Run migrations: `python setup.py`

### API Not Responding
- Check logs: `tail -f backend/logs/app.log`
- Ensure port 8000 is not in use
- Restart with: `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000`

### Speech Recognition Issues
- Check OpenAI API key
- Ensure audio format is supported (WAV, MP3)
- Verify Whisper model is downloaded

## Next Steps

1. **Configure Twilio**: Set up phone numbers and webhooks
2. **Setup OpenAI**: Get API key for Whisper
3. **Register Health Centers**: Add your partner clinics
4. **Test End-to-End**: Use mock call or test number
5. **Deploy**: Use Docker or cloud platform (AWS/GCP/Azure)
6. **Monitor**: Track analytics and system health

## Support & Documentation

- Full API docs: http://localhost:8000/redoc
- System architecture: See [README.md](../README.md)
- Contributing: See [CONTRIBUTING.md](../CONTRIBUTING.md)

---

**Happy Triaging! 🏥**
