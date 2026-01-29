"""
Example: Complete Healthcare Triage System In Action

This file demonstrates the entire workflow from patient call to escalation.
"""

# ============================================================================
# SCENARIO: Rural patient calls with fever and cough symptoms
# ============================================================================

# STEP 1: Patient Calls System
# ────────────────────────────────────────────────────────────────────────────
# Patient dials: +91-XXXX-TRIAGE (Twilio number)
# 
# System receives: Incoming call from +919876543210
# Greeting (in Hindi): "नमस्ते! स्वास्थ्य सेवा ट्रायेज सिस्टम में आपका स्वागत है। 
#                       कृपया अपने लक्षणों का वर्णन करें।"
# Greeting (in English): "Hello! Welcome to the Healthcare Triage System. 
#                        Please describe what symptoms you are experiencing."


# STEP 2: Patient Records Message
# ────────────────────────────────────────────────────────────────────────────
# Patient (in English): "I have been having severe fever and dry cough for 
#                        3 days. I also have body aches. My temperature 
#                        is very high. I'm having difficulty breathing."

# STEP 3: API Request to Process Call
# ────────────────────────────────────────────────────────────────────────────

import requests
import json

# The backend receives and processes:
call_data = {
    "patient_id": 1,
    "call_sid": "CA1234567890abcdef",
    "phone_number": "+919876543210",
    "language": "en",
    "patient_age": 42,
    "audio_data": b"<binary audio data>",
    "comorbidities": "Diabetes"
}

# STEP 4: Speech-to-Text Conversion (Whisper)
# ────────────────────────────────────────────────────────────────────────────
# Whisper transcription result:
transcription = """
I have been having severe fever and dry cough for 3 days. 
I also have body aches. My temperature is very high. 
I'm having difficulty breathing.
"""
asr_confidence = 0.92  # 92% confidence

print("\n📝 SPEECH-TO-TEXT RESULT:")
print(f"Transcription: {transcription}")
print(f"Confidence: {asr_confidence:.0%}")


# STEP 5: NLP Symptom Extraction
# ────────────────────────────────────────────────────────────────────────────
# spaCy extracts symptoms:
symptoms = [
    {
        "symptom": "fever",
        "keyword_matched": "severe fever",
        "confidence": 0.95,
        "duration": "3 days",
        "severity": "severe"
    },
    {
        "symptom": "cough",
        "keyword_matched": "dry cough",
        "confidence": 0.93,
        "duration": "3 days",
        "severity": "moderate"
    },
    {
        "symptom": "body_pain",
        "keyword_matched": "body aches",
        "confidence": 0.88,
        "duration": "3 days",
        "severity": "moderate"
    },
    {
        "symptom": "respiratory_distress",
        "keyword_matched": "difficulty breathing",
        "confidence": 0.91,
        "duration": None,
        "severity": "severe"
    }
]

print("\n🔍 EXTRACTED SYMPTOMS:")
for symptom in symptoms:
    print(f"  • {symptom['symptom']}: {symptom['confidence']:.0%} confidence")
    print(f"    Duration: {symptom['duration']}, Severity: {symptom['severity']}")


# STEP 6: Disease Prediction
# ────────────────────────────────────────────────────────────────────────────
# Symptom-disease mapping predicts:
predicted_disease = "pneumonia"
disease_confidence = 0.78

print("\n🏥 DISEASE PREDICTION:")
print(f"Predicted: {predicted_disease.upper()}")
print(f"Confidence: {disease_confidence:.0%}")


# STEP 7: Risk Assessment & Urgency
# ────────────────────────────────────────────────────────────────────────────
# ML model calculates risk score
risk_assessment = {
    "risk_score": 0.85,  # ≥ 0.8 = CRITICAL
    "urgency_level": "critical",
    "requires_escalation": True,
    "critical_factors": [
        "High disease risk score (0.85)",
        "Multiple high-severity symptoms (4)",
        "Critical symptoms detected: respiratory_distress"
    ],
    "recommendations": [
        "🚨 EMERGENCY: Call ambulance immediately",
        "Proceed to nearest hospital emergency department",
        "Monitor vital signs continuously",
        "Use face mask if available",
        "Avoid crowded places"
    ]
}

print("\n⚠️  RISK ASSESSMENT:")
print(f"Risk Score: {risk_assessment['risk_score']:.2f} (CRITICAL)")
print(f"Urgency Level: {risk_assessment['urgency_level'].upper()}")
print(f"\nCritical Factors:")
for factor in risk_assessment['critical_factors']:
    print(f"  • {factor}")
print(f"\nRecommendations:")
for i, rec in enumerate(risk_assessment['recommendations'], 1):
    print(f"  {i}. {rec}")


# STEP 8: ESCALATION TRIGGERED
# ────────────────────────────────────────────────────────────────────────────
escalation_result = {
    "sms_alerts_sent": True,
    "calls_forwarded": True,
    "health_center_contacted": True,
    "details": [
        "SMS alert sent to patient",
        "Alert sent to City General Hospital",
        "Call forwarded to +919876543210 (City General Hospital)"
    ]
}

print("\n🚨 ESCALATION ACTIONS TRIGGERED:")
print("✓ SMS Alert to Patient")
patient_sms = """
EMERGENCY ALERT: Please call 108 or proceed to nearest hospital immediately. 
Symptoms: fever, cough, body pain, respiratory distress. 
Healthcare Triage System
"""
print(f"  Message: {patient_sms}")

print("\n✓ SMS Alert to Health Center")
health_center_sms = """
🚨 MEDICAL ALERT 🚨

Patient: Raj Kumar (if registered)
Phone: +919876543210
Risk Level: CRITICAL

Reported Symptoms:
Severe fever (3 days), dry cough, body aches, difficulty breathing

Please call patient immediately.
Healthcare Triage System
"""
print(f"  Message: {health_center_sms}")

print("\n✓ Call Forwarding")
print("  Patient's call automatically forwarded to:")
print("  → City General Hospital (+919876543210)")
print("  → Primary Health Center - West (if first unavailable)")


# STEP 9: Database Recording
# ────────────────────────────────────────────────────────────────────────────
database_entry = {
    "CallLog": {
        "id": 1,
        "patient_id": 1,
        "call_sid": "CA1234567890abcdef",
        "phone_number": "+919876543210",
        "status": "completed",
        "urgency_level": "critical",
        "risk_score": 0.85,
        "escalated": True,
        "speech_text": transcription,
        "recognized_symptoms": str(symptoms),
        "medical_advice": "\n".join(risk_assessment['recommendations']),
        "created_at": "2024-01-29T10:30:00"
    },
    "Alert": {
        "id": 1,
        "patient_id": 1,
        "call_log_id": 1,
        "alert_type": "emergency",
        "risk_score": 0.85,
        "status": "sent",
        "sms_sent": True,
        "call_forwarded": True,
        "health_center_id": 1,
        "created_at": "2024-01-29T10:30:15"
    }
}

print("\n💾 DATABASE ENTRIES CREATED:")
print("CallLog:")
print(f"  • ID: {database_entry['CallLog']['id']}")
print(f"  • Status: {database_entry['CallLog']['status']}")
print(f"  • Risk Score: {database_entry['CallLog']['risk_score']}")
print(f"  • Escalated: {database_entry['CallLog']['escalated']}")

print("\nAlert:")
print(f"  • ID: {database_entry['Alert']['id']}")
print(f"  • Type: {database_entry['Alert']['alert_type']}")
print(f"  • Status: {database_entry['Alert']['status']}")


# STEP 10: Analytics Updated
# ────────────────────────────────────────────────────────────────────────────
analytics = {
    "total_calls_today": 150,
    "escalated_today": 23,
    "critical_cases_today": 5,
    "average_risk_score": 0.52,
    "most_common_symptom": "fever",
    "most_predicted_disease": "pneumonia",
    "alerts_sent": 23,
    "sms_alerts": 23,
    "calls_forwarded": 8
}

print("\n📊 SYSTEM ANALYTICS UPDATED:")
print(f"  Total Calls (Today): {analytics['total_calls_today']}")
print(f"  Escalated Cases: {analytics['escalated_today']}")
print(f"  Critical Cases: {analytics['critical_cases_today']}")
print(f"  Average Risk Score: {analytics['average_risk_score']:.2f}")


# STEP 11: System Response to Patient
# ────────────────────────────────────────────────────────────────────────────
system_response = """
Thank you for calling the Healthcare Triage System. 
Our system has analyzed your symptoms and determined this is a medical emergency.

Your call has been forwarded to City General Hospital.
A healthcare provider will speak with you shortly.

If the line drops, call emergency number 108 immediately.
"""

print("\n🎤 SYSTEM RESPONSE TO PATIENT:")
print(system_response)


# STEP 12: Health Center View (Dashboard)
# ────────────────────────────────────────────────────────────────────────────
print("\n\n" + "="*70)
print("HEALTH CENTER DASHBOARD VIEW")
print("="*70)

health_center_view = {
    "incoming_alert": {
        "severity": "CRITICAL",
        "patient_name": "Raj Kumar",
        "phone": "+919876543210",
        "age": 42,
        "symptoms": "Severe fever, dry cough, body aches, difficulty breathing",
        "duration": "3 days",
        "risk_score": 0.85,
        "predicted_disease": "pneumonia",
        "comorbidities": "Diabetes",
        "timestamp": "2024-01-29 10:30:15"
    }
}

print("\n🚨 INCOMING ALERT:")
alert = health_center_view['incoming_alert']
print(f"Severity: {alert['severity']}")
print(f"Patient: {alert['patient_name']} ({alert['age']} yrs)")
print(f"Phone: {alert['phone']}")
print(f"Symptoms: {alert['symptoms']}")
print(f"Duration: {alert['duration']}")
print(f"Risk Score: {alert['risk_score']:.0%}")
print(f"Predicted Diagnosis: {alert['predicted_disease']}")
print(f"Comorbidities: {alert['comorbidities']}")
print(f"Time: {alert['timestamp']}")
print(f"\n→ Doctor should IMMEDIATELY respond to incoming call")


# STEP 13: API Response Summary
# ────────────────────────────────────────────────────────────────────────────
api_response = {
    "status": "completed",
    "call_id": 1,
    "analysis": {
        "speech_text": transcription,
        "asr_confidence": asr_confidence,
        "symptoms_extracted": symptoms,
        "primary_disease_prediction": predicted_disease,
        "disease_confidence": disease_confidence,
        "risk_score": 0.85,
        "urgency_level": "critical",
        "requires_escalation": True,
        "recommendations": risk_assessment['recommendations'],
        "critical_factors": risk_assessment['critical_factors']
    },
    "escalation_details": {
        "sms_alerts_sent": True,
        "calls_forwarded": True,
        "health_center_contacted": "City General Hospital",
        "health_center_phone": "+919876543210"
    },
    "processing_time_ms": 2847
}

print("\n\n" + "="*70)
print("FINAL API RESPONSE")
print("="*70)
print(json.dumps(api_response, indent=2, default=str))


# STEP 14: Outcome
# ────────────────────────────────────────────────────────────────────────────
print("\n\n" + "="*70)
print("OUTCOME")
print("="*70)
print("""
✅ Patient Safety: Call automatically escalated to emergency
✅ Speed: Entire process completed in 2.8 seconds
✅ Accuracy: ML model 85% confident of pneumonia diagnosis
✅ Response: Health center received alert and is responding
✅ Documentation: Full audit trail recorded for medical review
✅ Analytics: System data aggregated for public health insights

🎯 Result: Life-saving intervention in a critical medical emergency
""")

print("\n" + "="*70)
print("This demonstrates the complete end-to-end workflow of the")
print("Healthcare Triage System - from voice call to emergency response!")
print("="*70)
