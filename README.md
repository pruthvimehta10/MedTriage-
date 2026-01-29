# Healthcare Triage System - Architecture & Documentation

## Project Overview

AI-powered automated voice-based healthcare triage system for rural communities. Users call a phone number, describe symptoms via voice, and receive automated preliminary diagnosis and recommendations.

## System Architecture

### Microservices Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                       TWILIO IVR                               │
│                   (Phone Entry Point)                          │
└──────────────────────────┬──────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                             │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐ │
│  │  ASR Service     │  │  NLP Service     │  │ Risk Engine  │ │
│  │  (Whisper API)   │  │  (spaCy + Rules) │  │ (ML Models)  │ │
│  └──────────────────┘  └──────────────────┘  └──────────────┘ │
│                                                                 │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐ │
│  │ Call Flow Engine │  │ Escalation Logic │  │ Twilio SMS   │ │
│  │  (Orchestration) │  │  (High-Risk)     │  │ Service      │ │
│  └──────────────────┘  └──────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ PostgreSQL   │  │    Redis     │  │   Analytics  │
│   Database   │  │    Cache     │  │  Dashboard   │
└──────────────┘  └──────────────┘  └──────────────┘
```

## Core Components

### 1. ASR (Automatic Speech Recognition)
- **Service**: `app/services/asr_service.py`
- **Technology**: OpenAI Whisper API
- **Features**:
  - Multi-language support (English, Hindi)
  - Offline-capable fallback
  - Confidence scoring

### 2. NLP (Natural Language Processing)
- **Service**: `app/services/nlp_service.py`
- **Technology**: spaCy + Pattern Matching
- **Extracts**:
  - Symptoms with confidence
  - Duration and severity
  - Associated conditions

### 3. Risk Prediction
- **Service**: `app/services/risk_predictor.py`
- **Features**:
  - ML-based risk scoring (0-1)
  - Urgency level classification
  - Critical factor identification
  - Rule-based fallback

### 4. Call Flow Orchestration
- **Service**: `app/services/call_flow_service.py`
- **Stages**:
  1. Speech-to-text
  2. Symptom extraction
  3. Disease prediction
  4. Risk assessment
  5. Escalation if needed
  6. Medical advice generation

### 5. Escalation Engine
- **Trigger**: Risk score ≥ 0.8 or critical symptoms
- **Actions**:
  - SMS alert to patient
  - SMS alert to nearest health center
  - Call forwarding to health center
  - Database logging

### 6. Telephony Integration
- **Service**: `app/integrations/twilio_service.py`
- **Capabilities**:
  - Inbound call handling
  - Call recording
  - Call forwarding
  - SMS sending
  - Alternative: Fast2SMS gateway

## API Endpoints

### Patients
- `POST /api/v1/patients/` - Create patient
- `GET /api/v1/patients/{patient_id}` - Get patient
- `GET /api/v1/patients/phone/{phone_number}` - Get by phone
- `PUT /api/v1/patients/{patient_id}` - Update patient

### Calls
- `POST /api/v1/calls/initiate` - Start call session
- `POST /api/v1/calls/process` - Process call with audio
- `GET /api/v1/calls/{call_id}` - Get call details
- `GET /api/v1/calls/patient/{patient_id}` - Get patient calls

### Health Centers
- `POST /api/v1/health-centers/` - Register center
- `GET /api/v1/health-centers/{center_id}` - Get center
- `GET /api/v1/health-centers/` - List by city
- `PUT /api/v1/health-centers/{center_id}` - Update

### Alerts
- `POST /api/v1/alerts/` - Create alert
- `GET /api/v1/alerts/patient/{patient_id}` - Get alerts
- `PATCH /api/v1/alerts/{alert_id}/acknowledge` - Acknowledge
- `PATCH /api/v1/alerts/{alert_id}/close` - Close alert

### Analytics
- `GET /api/v1/analytics/summary` - Overall stats
- `GET /api/v1/analytics/daily` - Daily breakdown
- `GET /api/v1/analytics/disease-distribution` - Disease stats
- `GET /api/v1/analytics/urgency-distribution` - Risk levels

## Database Schema

### Key Tables
- **patients**: Patient demographics, location, medical history
- **call_logs**: Call records, transcriptions, symptoms, outcomes
- **symptom_records**: Extracted symptoms with confidence
- **health_centers**: Partner clinics, contact info, location
- **alerts**: Emergency alerts and escalations
- **analytics**: Daily/weekly/monthly statistics

## Configuration

All settings via `app/core/config.py` and `.env` file:
- Database connection
- Twilio credentials
- OpenAI API keys
- ML model paths
- Risk thresholds
- Language preferences

## Deployment

### Docker Deployment
```bash
cd deployment/docker
docker-compose up -d
```

### Services
- Backend API: http://localhost:8000
- Database Admin: http://localhost:8080
- Documentation: http://localhost:8000/docs

## Security & Privacy

- End-to-end encryption for sensitive data
- HIPAA-compliant logging
- Role-based access control
- Data retention policies
- GDPR compliance ready

## Performance Considerations

- Connection pooling for database
- Redis caching for repeated queries
- Async processing with Celery
- Horizontal scaling ready
- Low-bandwidth operation support

## Multilingual Support

- **English (en)**: Full implementation
- **Hindi (hi)**: Speech and text support
- **Extensible**: Easy to add more languages

## Monitoring & Logging

- Structured logging with loguru
- JSON format for log aggregation
- Error tracking and reporting
- Performance metrics
- Call analytics dashboard

## Next Steps

1. Configure Twilio account
2. Set up OpenAI API credentials
3. Deploy PostgreSQL database
4. Train ML models on local data
5. Configure health center network
6. Test end-to-end flow
7. Deploy to cloud (AWS/GCP/Azure)
