from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, Time, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from db import Base
from sqlalchemy.dialects.postgresql import JSONB, UUID
import uuid

# ==========================================
# 1. RELATIONSHIP (JUNCTION) TABLES
# ==========================================
# class DischargeSummary(Base):
#     __tablename__ = "discharge_summaries"
    
#     id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     patient_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))
    
#     # Will track whether this is an auto-saved 'Draft' or 'Finalized' document
#     status = Column(String, default="Draft") 
    
#     # Stores the raw, incomplete React form state dynamically
#     form_progression_data = Column(JSONB) 
    
#     # Timestamps
#     last_saved_at = Column(DateTime)

class RelAppointmentsPatients(Base):
    __tablename__ = "rel_appointments_patients"
    id = Column(UUID(as_uuid=True), primary_key=True)
    appointments_id = Column(UUID(as_uuid=True), ForeignKey("appointments.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelAppointmentsPatientVisits(Base):
    __tablename__ = "rel_appointments_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))
    appointments_id = Column(UUID(as_uuid=True), ForeignKey("appointments.id"))

class RelAppointmentsDoctors(Base):
    __tablename__ = "rel_appointments_doctors"
    id = Column(UUID(as_uuid=True), primary_key=True)
    appointments_id = Column(UUID(as_uuid=True), ForeignKey("appointments.id"))
    doctors_id = Column(UUID(as_uuid=True), ForeignKey("doctors.id"))

class RelPatientVisitsPatients(Base):
    __tablename__ = "rel_patient_visits_patients"
    id = Column(UUID(as_uuid=True), primary_key=True)
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelDiagnosesPatientVisits(Base):
    __tablename__ = "rel_diagnoses_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    diagnoses_id = Column(UUID(as_uuid=True), ForeignKey("diagnoses.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelClinicalNotesPatientVisits(Base):
    __tablename__ = "rel_clinical_notes_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    clinical_notes_id = Column(UUID(as_uuid=True), ForeignKey("clinical_notes.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelVitalsPatientVisits(Base):
    __tablename__ = "rel_patient_visits_vitals"
    id = Column(UUID(as_uuid=True), primary_key=True)
    vitals_id = Column(UUID(as_uuid=True), ForeignKey("vitals.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelTreatmentPlansPatientVisits(Base):
    __tablename__ = "rel_patient_visits_treatment_plans"
    id = Column(UUID(as_uuid=True), primary_key=True)
    treatment_plans_id = Column(UUID(as_uuid=True), ForeignKey("treatment_plans.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelDoctorsPatientVisits(Base):
    __tablename__ = "rel_doctors_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    doctors_id = Column(UUID(as_uuid=True), ForeignKey("doctors.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelExaminationsPatientVisits(Base):
    __tablename__ = "rel_examinations_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    examinations_id = Column(UUID(as_uuid=True), ForeignKey("examinations.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelFollowUpsPatientVisits(Base):
    __tablename__ = "rel_follow_ups_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    follow_ups_id = Column(UUID(as_uuid=True), ForeignKey("follow_ups.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelDocumentsPatientVisits(Base):
    __tablename__ = "rel_documents_patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    documents_id = Column(UUID(as_uuid=True), ForeignKey("documents.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelPatientsPrescription(Base):
    __tablename__ = "rel_patients_prescription"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescription_id = Column(UUID(as_uuid=True), ForeignKey("prescription.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelDocumentsPatients(Base):
    __tablename__ = "rel_documents_patients"
    id = Column(UUID(as_uuid=True), primary_key=True)
    documents_id = Column(UUID(as_uuid=True), ForeignKey("documents.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelInvoicesPatients(Base):
    __tablename__ = "rel_invoices_patients"
    id = Column(UUID(as_uuid=True), primary_key=True)
    invoices_id = Column(UUID(as_uuid=True), ForeignKey("invoices.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelPharmacyBillingPatients(Base):
    __tablename__ = "rel_patients_pharmacy_billing"
    id = Column(UUID(as_uuid=True), primary_key=True)
    pharmacy_billing_id = Column(UUID(as_uuid=True), ForeignKey("pharmacy_billing.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelDispenseRecordsPatients(Base):
    __tablename__ = "rel_dispense_records_patients"
    id = Column(UUID(as_uuid=True), primary_key=True)
    dispense_records_id = Column(UUID(as_uuid=True), ForeignKey("dispense_records.id"))
    patients_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))

class RelPatientVisitsPrescription(Base):
    __tablename__ = "rel_patient_visits_prescription"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescription_id = Column(UUID(as_uuid=True), ForeignKey("prescription.id"))
    patient_visits_id = Column(UUID(as_uuid=True), ForeignKey("patient_visits.id"))

class RelPrescriptionPrescriptionItems(Base):
    __tablename__ = "rel_prescription_prescription_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescription_items_id = Column(UUID(as_uuid=True), ForeignKey("prescription_items.id"))
    prescription_id = Column(UUID(as_uuid=True), ForeignKey("prescription.id"))

class RelMedicinesPrescriptionItems(Base):
    __tablename__ = "rel_medicines_prescription_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescription_items_id = Column(UUID(as_uuid=True), ForeignKey("prescription_items.id"))
    medicines_id = Column(UUID(as_uuid=True), ForeignKey("medicines.id"))

class RelDispenseRecordsPrescription(Base):
    __tablename__ = "rel_dispense_records_prescription"
    id = Column(UUID(as_uuid=True), primary_key=True)
    dispense_records_id = Column(UUID(as_uuid=True), ForeignKey("dispense_records.id"))
    prescription_id = Column(UUID(as_uuid=True), ForeignKey("prescription.id"))

class RelDispensingItemsMedicineBatches(Base):
    __tablename__ = "rel_dispensing_items_medicine_batches"
    id = Column(UUID(as_uuid=True), primary_key=True)
    dispensing_items_id = Column(UUID(as_uuid=True), ForeignKey("dispensing_items.id"))
    medicine_batches_id = Column(UUID(as_uuid=True), ForeignKey("medicine_batches.id"))

class RelMedicineBatchesMedicines(Base):
    __tablename__ = "rel_medicine_batches_medicines"
    id = Column(UUID(as_uuid=True), primary_key=True)
    medicine_batches_id = Column(UUID(as_uuid=True), ForeignKey("medicine_batches.id"))
    medicines_id = Column(UUID(as_uuid=True), ForeignKey("medicines.id"))

class RelDispenseRecordsDispensingItems(Base):
    __tablename__ = "rel_dispense_records_dispensing_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    dispense_records_id = Column(UUID(as_uuid=True), ForeignKey("dispense_records.id"))
    dispensing_items_id = Column(UUID(as_uuid=True), ForeignKey("dispensing_items.id"))

class RelInvoiceItemsInvoices(Base):
    __tablename__ = "rel_invoice_items_invoices"
    id = Column(UUID(as_uuid=True), primary_key=True)
    invoices_id = Column(UUID(as_uuid=True), ForeignKey("invoices.id"))
    invoice_items_id = Column(UUID(as_uuid=True), ForeignKey("invoice_items.id"))


# ==========================================
# 2. DATA MODELS (100% Schema Mapped)
# ==========================================

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(UUID(as_uuid=True), primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    specialization = Column(String)
    qualification = Column(String)
    phone_number = Column(String)
    email = Column(String)
    consultation_fee = Column(Integer)

class Examination(Base):
    __tablename__ = "examinations"
    id = Column(UUID(as_uuid=True), primary_key=True)
    examination_type = Column(String)
    findings = Column(Text)
    severity = Column(String)
    remarks = Column(Text)

class FollowUp(Base):
    __tablename__ = "follow_ups"
    id = Column(UUID(as_uuid=True), primary_key=True)
    followup_date = Column(Date)
    follow_up_type = Column(String)
    instructions = Column(Text)

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(UUID(as_uuid=True), primary_key=True)
    code = Column(String)
    appointment_date = Column(Date)
    appointment_time = Column(Time)
    chief_complaint = Column(String)
    status = Column(String)
    patient_type = Column(String)
    
    doctors = relationship("Doctor", secondary=RelAppointmentsDoctors.__table__, lazy="selectin")
    visits = relationship("PatientVisit", secondary=RelAppointmentsPatientVisits.__table__, lazy="selectin")

class Diagnosis(Base):
    __tablename__ = "diagnoses"
    id = Column(UUID(as_uuid=True), primary_key=True)
    diagnosis_name = Column(String)
    icd_code = Column(String)
    diagnosis_type = Column(String)

class ClinicalNote(Base):
    __tablename__ = "clinical_notes"
    id = Column(UUID(as_uuid=True), primary_key=True)
    chief_complaint = Column(String)
    history_of_present_illness = Column(String)
    duration = Column(String)
    severity = Column(String)
    associated_symptoms = Column(String)
    temperature = Column(Integer)
    blood_pressure_systolic = Column(Integer)
    blood_pressure_diastolic = Column(Integer)
    pulse_rate = Column(Integer)
    respiratory_rate = Column(Integer)
    oxygen_saturation = Column(Integer)
    weight_in_kg = Column(Integer)
    height_in_cm = Column(Integer)
    general_examination = Column(String)
    clinical_findings = Column(String)
    provisional_diagnosis = Column(String)
    diagnosis_type = Column(String)
    treatement_plane = Column(String)
    procedures_planned = Column(String)
    admission_required = Column(String)
    follow_up_date = Column(Date)
    follow_up_notes = Column(String)
    signed_at = Column(DateTime)

class Vital(Base):
    __tablename__ = "vitals"
    id = Column(UUID(as_uuid=True), primary_key=True)
    temperature = Column(String)
    blood_pressure_systolic = Column(Integer)
    blood_pressure_diastolic = Column(Integer)
    pulse_rate = Column(Integer)
    respiratory_rate = Column(Integer)
    oxygen_saturation = Column(Integer)
    height = Column(String)
    weight = Column(String)
    bmi = Column(String)
    blood_sugar = Column(String)
    pain_score = Column(String)
    notes = Column(Text)

class TreatmentPlan(Base):
    __tablename__ = "treatment_plans"
    id = Column(UUID(as_uuid=True), primary_key=True)
    treatment_title = Column(String)
    treatment_plan = Column(Text)
    duration = Column(String)
    precautions = Column(Text)
    notes = Column(Text)

class Medicine(Base):
    __tablename__ = "medicines"
    id = Column(UUID(as_uuid=True), primary_key=True)
    code = Column(String)
    name = Column(String)
    medicine_code = Column(String)
    generic_name = Column(String)
    category = Column(String)
    dosage_form = Column(String)
    strength = Column(String)
    unit = Column(String)
    manufacturer = Column(String)
    reorder_threshold = Column(Integer)

class MedicineBatch(Base):
    __tablename__ = "medicine_batches"
    id = Column(UUID(as_uuid=True), primary_key=True)
    batch_no = Column(String)
    manufacturing_date = Column(Date)
    expiry_date = Column(Date)
    purchase_price = Column(Integer)
    selling_price = Column(Integer)
    available_quantity = Column(Integer)
    initial_quantity = Column(Integer)
    
    medicines = relationship("Medicine", secondary=RelMedicineBatchesMedicines.__table__, lazy="selectin")

class PrescriptionItem(Base):
    __tablename__ = "prescription_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    code = Column(String)
    dosage = Column(String)
    frequency = Column(String)
    duration_days = Column(Integer)
    instructions = Column(Text)
    quantity_prescribed = Column(Integer)
    
    medicines = relationship("Medicine", secondary=RelMedicinesPrescriptionItems.__table__, lazy="selectin")

class Prescription(Base):
    __tablename__ = "prescription"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescription_date = Column(Date)
    status = Column(String)
    notes = Column(Text)
    
    prescription_items = relationship("PrescriptionItem", secondary=RelPrescriptionPrescriptionItems.__table__, lazy="selectin")

class Document(Base):
    __tablename__ = "documents"
    id = Column(UUID(as_uuid=True), primary_key=True)
    title = Column(String)
    file_url = Column(String)
    module_name = Column(String)

class InvoiceItem(Base):
    __tablename__ = "invoice_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    item_name = Column(String)
    quantity = Column(Integer)
    unit_price = Column(Integer)
    total = Column(Integer)

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(UUID(as_uuid=True), primary_key=True)
    invoice_date = Column(Date)
    due_date = Column(Date)
    category = Column(String)
    currency = Column(String)
    tax = Column(Integer)
    discount = Column(Integer)
    subtotal = Column(Integer)
    total = Column(Integer)
    amount_paid = Column(Integer)
    balance_due = Column(Integer)
    payment_method = Column(String)
    notes = Column(Text)
    status = Column(String)
    
    items = relationship("InvoiceItem", secondary=RelInvoiceItemsInvoices.__table__, lazy="selectin")

class PharmacyBilling(Base):
    __tablename__ = "pharmacy_billing"
    id = Column(UUID(as_uuid=True), primary_key=True)
    invoice_number = Column(String)
    total_amount = Column(Integer)
    tax_amount = Column(Integer)
    discount_amount = Column(Integer)
    net_amount = Column(Integer)
    payment_status = Column(String)

class DispensingItem(Base):
    __tablename__ = "dispensing_items"
    id = Column(UUID(as_uuid=True), primary_key=True)
    prescribed_quantity = Column(Integer)
    dispensed_quantity = Column(Integer)
    selling_price = Column(Integer)
    total_price = Column(Integer)
    
    batches = relationship("MedicineBatch", secondary=RelDispensingItemsMedicineBatches.__table__, lazy="selectin")

class DispenseRecord(Base):
    __tablename__ = "dispense_records"
    id = Column(UUID(as_uuid=True), primary_key=True)
    total_amount = Column(Integer)
    status = Column(String)
    
    linked_prescriptions = relationship("Prescription", secondary=RelDispenseRecordsPrescription.__table__, lazy="selectin")
    items = relationship("DispensingItem", secondary=RelDispenseRecordsDispensingItems.__table__, lazy="selectin")

class PatientVisit(Base):
    __tablename__ = "patient_visits"
    id = Column(UUID(as_uuid=True), primary_key=True)
    code = Column(String)
    visit_date = Column(Date)
    chief_complaint = Column(String)
    status = Column(String)

    diagnoses = relationship("Diagnosis", secondary=RelDiagnosesPatientVisits.__table__, lazy="selectin")
    clinical_notes = relationship("ClinicalNote", secondary=RelClinicalNotesPatientVisits.__table__, lazy="selectin")
    vitals = relationship("Vital", secondary=RelVitalsPatientVisits.__table__, lazy="selectin")
    treatment_plans = relationship("TreatmentPlan", secondary=RelTreatmentPlansPatientVisits.__table__, lazy="selectin")
    doctors = relationship("Doctor", secondary=RelDoctorsPatientVisits.__table__, lazy="selectin")
    examinations = relationship("Examination", secondary=RelExaminationsPatientVisits.__table__, lazy="selectin")
    follow_ups = relationship("FollowUp", secondary=RelFollowUpsPatientVisits.__table__, lazy="selectin")
    
    linked_appointments = relationship("Appointment", secondary=RelAppointmentsPatientVisits.__table__, lazy="selectin", overlaps="visits")
    prescriptions = relationship("Prescription", secondary=RelPatientVisitsPrescription.__table__, lazy="selectin")
    documents = relationship("Document", secondary=RelDocumentsPatientVisits.__table__, lazy="selectin")

class Patient(Base):
    __tablename__ = "patients"
    
    id = Column(UUID(as_uuid=True), primary_key=True)
    code = Column(String)

    first_name = Column(String)
    last_name = Column(String)
    date_of_birth = Column(Date)
    age = Column(Integer)
    gender = Column(String)
    blood_group = Column(String)

    phone_number = Column(String)
    email = Column(String)
    address = Column(Text)

    emergency_contact_name = Column(String)
    emergency_contact_number = Column(String)

    smoking = Column(String)
    alcohol = Column(String)
    status = Column(String)
    
    appointments = relationship("Appointment", secondary=RelAppointmentsPatients.__table__, lazy="selectin")
    visits = relationship("PatientVisit", secondary=RelPatientVisitsPatients.__table__, lazy="selectin")

    prescriptions = relationship("Prescription", secondary=RelPatientsPrescription.__table__, lazy="selectin")
    documents = relationship("Document", secondary=RelDocumentsPatients.__table__, lazy="selectin")
    invoices = relationship("Invoice", secondary=RelInvoicesPatients.__table__, lazy="selectin")
    pharmacy_bills = relationship("PharmacyBilling", secondary=RelPharmacyBillingPatients.__table__, lazy="selectin")
    dispense_records = relationship("DispenseRecord", secondary=RelDispenseRecordsPatients.__table__, lazy="selectin")