# Healthcare Triage System - API Reference

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
Currently uses no authentication (should be added in production with JWT)

---

## Patients API

### Create Patient
```http
POST /patients/
Content-Type: application/json

{
  "phone_number": "+919876543210",
  "name": "John Doe",
  "age": 35,
  "gender": "male",
  "location": "Springfield",
  "latitude": "40.7128",
  "longitude": "-74.0060",
  "preferred_language": "en",
  "medical_history": "Diabetes",
  "emergency_contact": "+919876543211"
}

Response: 201 Created
{
  "id": 1,
  "phone_number": "+919876543210",
  "name": "John Doe",
  "age": 35,
  "gender": "male",
  ...
}
```

### Get Patient
```http
GET /patients/{patient_id}

Response: 200 OK
{
  "id": 1,
  "phone_number": "+919876543210",
  ...
}
```

### Get Patient by Phone
```http
GET /patients/phone/{phone_number}
```

### Update Patient
```http
PUT /patients/{patient_id}
Content-Type: application/json

{
  "name": "Jane Doe",
  "age": 36
}
```

### List Patients
```http
GET /patients/?skip=0&limit=50

Response: 200 OK
[
  { ... },
  { ... }
]
```

---

## Calls API

### Initiate Call
```http
POST /calls/initiate
Content-Type: application/json

{
  "phone_number": "+919876543210",
  "language": "en"
}

Response: 201 Created
{
  "status": "initiated",
  "phone_number": "+919876543210",
  "language": "en",
  "patient_id": 1,
  "message": "Call ready for greeting"
}
```

### Process Call
```http
POST /calls/process
Content-Type: multipart/form-data

Form Data:
- audio: (file) audio.wav
- patient_id: 1
- call_sid: CA123456789
- phone_number: +919876543210
- language: en
- patient_age: 35
- comorbidities: Diabetes,Hypertension

Response: 200 OK
{
  "status": "completed",
  "call_id": 1,
  "analysis": {
    "symptoms_extracted": [
      {
        "symptom": "fever",
        "confidence": 0.9,
        "duration": "2 days",
        "severity": "high"
      }
    ],
    "primary_disease_prediction": "pneumonia",
    "disease_confidence": 0.75,
    "risk_score": 0.72,
    "urgency_level": "high",
    "requires_escalation": true,
    "medical_advice": [
      "Visit nearest health center as soon as possible",
      "Monitor temperature regularly"
    ]
  },
  "medical_advice": "..."
}
```

### Get Call Details
```http
GET /calls/{call_id}

Response: 200 OK
{
  "id": 1,
  "patient_id": 1,
  "call_sid": "CA123456789",
  "phone_number": "+919876543210",
  "status": "completed",
  "urgency_level": "high",
  "risk_score": 0.72,
  ...
}
```

### Get Patient Calls
```http
GET /calls/patient/{patient_id}?skip=0&limit=50
```

### List All Calls
```http
GET /calls/?skip=0&limit=100
```

---

## Health Centers API

### Create Health Center
```http
POST /health-centers/
Content-Type: application/json

{
  "name": "City General Hospital",
  "phone_number": "+919876543210",
  "email": "contact@hospital.com",
  "address": "123 Main Street",
  "city": "Springfield",
  "state": "IL",
  "pincode": "62701",
  "latitude": 39.7817,
  "longitude": -89.6501,
  "specialties": "Emergency,General Medicine,Pediatrics",
  "contact_doctor": "Dr. John Smith"
}

Response: 201 Created
{ ... same as request ... }
```

### Get Health Center
```http
GET /health-centers/{center_id}
```

### List Health Centers
```http
GET /health-centers/?city=Springfield&skip=0&limit=100
```

### Update Health Center
```http
PUT /health-centers/{center_id}
Content-Type: application/json

{
  "availability_status": true,
  "beds_available": 5
}
```

---

## Alerts API

### Create Alert
```http
POST /alerts/
Content-Type: application/json

{
  "patient_id": 1,
  "call_log_id": 1,
  "health_center_id": 1,
  "alert_type": "emergency",
  "risk_score": 0.9,
  "message": "Patient requires immediate medical attention"
}

Response: 201 Created
{ ... }
```

### Get Alert
```http
GET /alerts/{alert_id}
```

### Get Patient Alerts
```http
GET /alerts/patient/{patient_id}?skip=0&limit=50
```

### List Alerts with Filters
```http
GET /alerts/?status=pending&alert_type=emergency&skip=0&limit=100

Filters:
- status: pending, sent, acknowledged, closed
- alert_type: emergency, high_risk, follow_up
```

### Acknowledge Alert
```http
PATCH /alerts/{alert_id}/acknowledge

Response: 200 OK
{
  "status": "acknowledged",
  "alert_id": 1
}
```

### Close Alert
```http
PATCH /alerts/{alert_id}/close

Response: 200 OK
{
  "status": "closed",
  "alert_id": 1
}
```

---

## Analytics API

### Get Summary Statistics
```http
GET /analytics/summary?days=7

Response: 200 OK
{
  "total_calls": 150,
  "successful_calls": 145,
  "failed_calls": 5,
  "escalated_calls": 23,
  "average_call_duration": 245.5,
  "high_risk_cases": 18,
  "critical_cases": 5,
  "average_risk_score": 0.52,
  "alerts_generated": 23,
  "sms_alerts_sent": 23,
  "calls_forwarded": 8
}
```

### Get Daily Analytics
```http
GET /analytics/daily?days=30

Response: 200 OK
[
  {
    "date": "2024-01-29T00:00:00",
    "total_calls": 15,
    "successful_calls": 14,
    "escalated_calls": 3,
    "high_risk_cases": 2,
    "average_risk_score": 0.45
  },
  ...
]
```

### Get Disease Distribution
```http
GET /analytics/disease-distribution?days=30

Response: 200 OK
{
  "pneumonia": 15,
  "flu": 12,
  "covid": 8,
  ...
}
```

### Get Language Distribution
```http
GET /analytics/language-distribution?days=30

Response: 200 OK
{
  "en": 120,
  "hi": 80
}
```

### Get Urgency Distribution
```http
GET /analytics/urgency-distribution?days=30

Response: 200 OK
{
  "low": 60,
  "medium": 80,
  "high": 35,
  "critical": 5
}
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 404 | Not Found |
| 409 | Conflict (e.g., duplicate) |
| 500 | Internal Server Error |

---

## Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

---

## Example Workflows

### Complete Call Processing Workflow

```
1. POST /calls/initiate
   → Get patient_id

2. POST /calls/process (with audio file)
   → Receives full analysis
   → System automatically handles escalation if needed

3. GET /calls/{call_id}
   → Retrieve stored call details

4. GET /alerts/patient/{patient_id}
   → View any alerts generated

5. GET /analytics/summary
   → Monitor system performance
```

### Emergency Response Workflow

```
1. Incoming call triggers high-risk prediction
2. Alert created automatically
3. SMS sent to patient and nearest health center
4. Call forwarded to health center
5. Health center can view patient history
6. Alert status tracked and acknowledged
```

---

## Rate Limiting
Currently unlimited (should be added in production)

## CORS
Enabled for all origins (should be restricted in production)

---

For more information, see [README.md](../README.md) or [QUICK_START.md](../QUICK_START.md)
