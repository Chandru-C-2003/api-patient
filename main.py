from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from schema import DischargeSummaryUpdate, DischargeDataRequest
from db import sessionlocal
# Make sure DischargeSummary is added to your models.py if you haven't already!
from models import Patient
from query import get_patient, get_all_patients
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Change this to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def format_patient_data(patient: Patient):
    """
    Explicitly serializes 100% of the deeply nested end-to-end patient data.
    """
    first = patient.first_name or ""
    last = patient.last_name or ""
    full_name = f"{first} {last}".strip() or "Unknown Name"

    return {
        "patient_profile": {
            "id": patient.id,
            "code": patient.code,
            "full_name": full_name,
            "date_of_birth": patient.date_of_birth,
            "age": patient.age,
            "gender": patient.gender,
            "blood_group": patient.blood_group,
            "contact_info": {
                "phone_number": patient.phone_number,
                "email": patient.email,
                "address": patient.address
            },
            "emergency_contact": {
                "name": patient.emergency_contact_name,
                "number": patient.emergency_contact_number
            },
            "lifestyle": {
                "smoking": patient.smoking,
                "alcohol": patient.alcohol
            },
            "status": patient.status
        },
        "level_1_core": {
            "appointments": [
                {
                    "id": appt.id,
                    "code": appt.code,
                    "appointment_date": appt.appointment_date,
                    "appointment_time": appt.appointment_time,
                    "chief_complaint": appt.chief_complaint,
                    "patient_type": appt.patient_type,
                    "status": appt.status,
                    "doctors": [
                        {
                            "id": doc.id, 
                            "name": f"{doc.first_name or ''} {doc.last_name or ''}".strip(), 
                            "specialization": doc.specialization,
                            "qualification": doc.qualification,
                            "phone": doc.phone_number,
                            "email": doc.email,
                            "fee": doc.consultation_fee
                        } for doc in appt.doctors
                    ]
                } for appt in patient.appointments
            ],
            "visits": [
                {
                    "id": visit.id,
                    "code": visit.code,
                    "visit_date": visit.visit_date,
                    "chief_complaint": visit.chief_complaint,
                    "status": visit.status,
                    
                    "linked_appointments": [{"id": a.id, "code": a.code, "date": a.appointment_date, "time": a.appointment_time} for a in visit.linked_appointments],

                    "diagnoses": [{"id": d.id, "diagnosis_name": d.diagnosis_name, "icd_code": d.icd_code, "type": d.diagnosis_type} for d in visit.diagnoses],
                    
                    "clinical_notes": [
                        {
                            "id": c.id, 
                            "chief_complaint": c.chief_complaint, 
                            "history_of_present_illness": c.history_of_present_illness,
                            "duration": c.duration,
                            "severity": c.severity,
                            "associated_symptoms": c.associated_symptoms,
                            "temperature": c.temperature,
                            "blood_pressure_systolic": c.blood_pressure_systolic,
                            "blood_pressure_diastolic": c.blood_pressure_diastolic,
                            "pulse_rate": c.pulse_rate,
                            "respiratory_rate": c.respiratory_rate,
                            "oxygen_saturation": c.oxygen_saturation,
                            "weight_in_kg": c.weight_in_kg,
                            "height_in_cm": c.height_in_cm,
                            "general_examination": c.general_examination,
                            "clinical_findings": c.clinical_findings,
                            "provisional_diagnosis": c.provisional_diagnosis,
                            "diagnosis_type": c.diagnosis_type,
                            "treatement_plane": c.treatement_plane,
                            "procedures_planned": c.procedures_planned,
                            "admission_required": c.admission_required,
                            "follow_up_date": c.follow_up_date,
                            "follow_up_notes": c.follow_up_notes,
                            "signed_at": c.signed_at
                        } for c in visit.clinical_notes
                    ],
                    
                    "vitals": [
                        {
                            "id": v.id, 
                            "temperature": v.temperature,
                            "bp_systolic": v.blood_pressure_systolic, 
                            "bp_diastolic": v.blood_pressure_diastolic, 
                            "pulse_rate": v.pulse_rate,
                            "respiratory_rate": v.respiratory_rate,
                            "oxygen_saturation": v.oxygen_saturation,
                            "height": v.height,
                            "weight": v.weight,
                            "bmi": v.bmi,
                            "blood_sugar": v.blood_sugar,
                            "pain_score": v.pain_score,
                            "notes": v.notes
                        } for v in visit.vitals
                    ],
                    
                    "treatment_plans": [
                        {
                            "id": t.id, 
                            "title": t.treatment_title, 
                            "plan": t.treatment_plan,
                            "duration": t.duration,
                            "precautions": t.precautions,
                            "notes": t.notes
                        } for t in visit.treatment_plans
                    ],
                    
                    "doctors": [
                        {
                            "id": doc.id, 
                            "name": f"{doc.first_name or ''} {doc.last_name or ''}".strip(), 
                            "specialization": doc.specialization
                        } for doc in visit.doctors
                    ],
                    
                    "examinations": [
                        {
                            "id": e.id, 
                            "type": e.examination_type, 
                            "findings": e.findings, 
                            "severity": e.severity,
                            "remarks": e.remarks
                        } for e in visit.examinations
                    ],
                    
                    "follow_ups": [
                        {
                            "id": f.id, 
                            "date": f.followup_date, 
                            "type": f.follow_up_type, 
                            "instructions": f.instructions
                        } for f in visit.follow_ups
                    ],
                    
                    "visit_documents": [
                        {
                            "id": d.id, 
                            "title": d.title, 
                            "url": d.file_url,
                            "module": d.module_name
                        } for d in visit.documents
                    ],

                    "prescriptions": [
                        {
                            "id": p.id,
                            "prescription_date": p.prescription_date,
                            "status": p.status,
                            "notes": p.notes,
                            "prescription_items": [
                                {
                                    "id": item.id,
                                    "dosage": item.dosage,
                                    "frequency": item.frequency,
                                    "duration_days": item.duration_days,
                                    "instructions": item.instructions,
                                    "quantity_prescribed": item.quantity_prescribed,
                                    "medicines": [
                                        {
                                            "id": med.id,
                                            "name": med.name,
                                            "medicine_code": med.medicine_code,
                                            "generic_name": med.generic_name,
                                            "category": med.category,
                                            "dosage_form": med.dosage_form,
                                            "strength": med.strength,
                                            "unit": med.unit,
                                            "manufacturer": med.manufacturer,
                                            "reorder_threshold": med.reorder_threshold
                                        } for med in item.medicines
                                    ]
                                } for item in p.prescription_items
                            ]
                        } for p in visit.prescriptions
                    ]
                } for visit in patient.visits
            ]
        },
        "level_3_administrative": {
            "prescriptions": [
                {
                    "id": p.id,
                    "date": p.prescription_date,
                    "status": p.status,
                    "notes": p.notes,
                    "items": [
                        {
                            "id": item.id, 
                            "dosage": item.dosage, 
                            "frequency": item.frequency, 
                            "duration": item.duration_days, 
                            "instructions": item.instructions,
                            "quantity_prescribed": item.quantity_prescribed,
                            "medicines": [{"id": m.id, "name": m.name, "generic_name": m.generic_name} for m in item.medicines]
                        } for item in p.prescription_items
                    ]
                } for p in patient.prescriptions
            ],
            "documents": [
                {
                    "id": d.id, 
                    "title": d.title, 
                    "url": d.file_url,
                    "module": d.module_name
                } for d in patient.documents
            ],
            "invoices": [
                {
                    "id": i.id, 
                    "invoice_date": i.invoice_date,
                    "due_date": i.due_date,
                    "category": i.category,
                    "currency": i.currency,
                    "tax": i.tax,
                    "discount": i.discount,
                    "subtotal": i.subtotal,
                    "total": i.total, 
                    "amount_paid": i.amount_paid,
                    "balance_due": i.balance_due,
                    "payment_method": i.payment_method,
                    "status": i.status,
                    "notes": i.notes,
                    "line_items": [
                        {
                            "id": item.id, 
                            "name": item.item_name, 
                            "qty": item.quantity, 
                            "unit_price": item.unit_price, 
                            "total": item.total
                        } for item in i.items
                    ]
                } for i in patient.invoices
            ],
            "pharmacy_billing": [
                {
                    "id": pb.id, 
                    "invoice_number": pb.invoice_number, 
                    "total_amount": pb.total_amount,
                    "tax_amount": pb.tax_amount,
                    "discount_amount": pb.discount_amount,
                    "net_amount": pb.net_amount,
                    "payment_status": pb.payment_status
                    # "billing_items": [...] Temporarily removed until DB schema relationship is added
                } for pb in patient.pharmacy_bills
            ],
            "dispense_records": [
                {
                    "id": dr.id, 
                    "total_amount": dr.total_amount, 
                    "status": dr.status,
                    "fulfilled_prescriptions": [{"id": p.id, "date": p.prescription_date} for p in dr.linked_prescriptions],
                    "dispensed_items": [
                        {
                            "id": item.id, 
                            "prescribed_qty": item.prescribed_quantity, 
                            "dispensed_qty": item.dispensed_quantity, 
                            "selling_price": item.selling_price,
                            "total_price": item.total_price,
                            "medicine_batches": [
                                {
                                    "batch_no": batch.batch_no,
                                    "manufacturing_date": batch.manufacturing_date,
                                    "expiry_date": batch.expiry_date,
                                    "purchase_price": batch.purchase_price,
                                    "selling_price": batch.selling_price,
                                    "available_qty": batch.available_quantity,
                                    "initial_qty": batch.initial_quantity,
                                    "medicine": [{"name": m.name, "category": m.category} for m in batch.medicines]
                                } for batch in item.batches
                            ]
                        } for item in dr.items
                    ]
                } for dr in patient.dispense_records
            ]
        }
    }


# ==========================================
# API ENDPOINTS
# ==========================================

@app.get("/")
def Backend():
    return {"message": "Backend Running Successfully"}

@app.get("/patient")
def get_all_patients_report(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """
    Fetches all patients. Uses skip and limit for pagination (default loads 50 at a time).
    """
    patients_data = get_all_patients(db, skip=skip, limit=limit)
    
    if not patients_data:
        return []
    
    return [format_patient_data(patient) for patient in patients_data]

@app.get("/patient/{identifier}")
def get_full_patient_report(identifier: str, db: Session = Depends(get_db)):
    """
    Fetches a single patient completely end-to-end.
    """
    patient_data = get_patient(db, identifier)
    
    if not patient_data:
        raise HTTPException(status_code=404, detail="Patient not found")
        
    return format_patient_data(patient_data)

@app.post("/patient/{identifier}/discharge-data")
def get_selective_discharge_data(
    identifier: str, 
    request: DischargeDataRequest, 
    db: Session = Depends(get_db)
):
    """
    Fetches specific sections of a patient's clinical history for the Discharge Summary UI tabs.
    """
    patient = get_patient(db, identifier)
    
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    response_data = {
        "patient_info": {
            "id": patient.id,
            "patient_code": patient.code,
            "name": f"{patient.first_name or ''} {patient.last_name or ''}".strip(),
            "age": patient.age,
            "gender": patient.gender,
            "blood_group": patient.blood_group
        }
    }

    sections = request.selected_sections

    if "diagnosis" in sections:
        all_diagnoses = []
        for visit in patient.visits:
            for d in visit.diagnoses:
                all_diagnoses.append({"visit_date": visit.visit_date, "diagnosis": d.diagnosis_name, "type": d.diagnosis_type, "icd": d.icd_code})
        response_data["diagnosis"] = all_diagnoses

    if "complaints" in sections:
        all_complaints = []
        for visit in patient.visits:
            if visit.chief_complaint:
                all_complaints.append({"visit_date": visit.visit_date, "complaint": visit.chief_complaint})
            for c in visit.clinical_notes:
                if c.chief_complaint:
                    all_complaints.append({"visit_date": visit.visit_date, "complaint": c.chief_complaint, "history": c.history_of_present_illness})
        response_data["complaints"] = all_complaints

    if "vitals" in sections:
        all_vitals = []
        for visit in patient.visits:
            for v in visit.vitals:
                all_vitals.append({
                    "date": visit.visit_date,
                    "bp": f"{v.blood_pressure_systolic}/{v.blood_pressure_diastolic}",
                    "pulse": v.pulse_rate,
                    "temp": v.temperature,
                    "spo2": v.oxygen_saturation,
                    "weight": v.weight
                })
        response_data["vitals"] = all_vitals

    if "examinations" in sections:
        all_exams = []
        for visit in patient.visits:
            for e in visit.examinations:
                all_exams.append({
                    "date": visit.visit_date,
                    "type": e.examination_type,
                    "findings": e.findings,
                    "severity": e.severity
                })
        response_data["examinations"] = all_exams

    if "investigation" in sections:
        response_data["investigation"] = [
            {"title": d.title, "url": d.file_url, "module": d.module_name} 
            for d in patient.documents
        ]

    if "notes" in sections:
        all_notes = []
        for visit in patient.visits:
            for c in visit.clinical_notes:
                all_notes.append({
                    "date": visit.visit_date,
                    "clinical_findings": c.clinical_findings,
                    "general_exam": c.general_examination
                })
        response_data["notes"] = all_notes

    if "treatment" in sections:
        all_treatments = []
        for visit in patient.visits:
            for t in visit.treatment_plans:
                all_treatments.append({
                    "date": visit.visit_date,
                    "title": t.treatment_title,
                    "plan": t.treatment_plan,
                    "duration": t.duration
                })
        response_data["treatment"] = all_treatments

    if "medication" in sections:
        all_meds = []
        for p in patient.prescriptions:
            for item in p.prescription_items:
                med_names = [m.name for m in item.medicines]
                all_meds.append({
                    "date": p.prescription_date,
                    "medicine": ", ".join(med_names),
                    "dosage": item.dosage,
                    "frequency": item.frequency,
                    "duration": item.duration_days,
                    "instructions": item.instructions
                })
        response_data["medication"] = all_meds

    return response_data