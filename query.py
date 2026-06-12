from sqlalchemy.orm import Session, selectinload

from models import (
    Patient,
    PatientVisit,
    Prescription,
    PrescriptionItem
)


def get_patient(db: Session, identifier: str):

    query = (
        db.query(Patient)
        .options(

            selectinload(Patient.appointments),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.diagnoses),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.clinical_notes),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.vitals),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.treatment_plans),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.doctors),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.examinations),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.follow_ups),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.prescriptions)
            .selectinload(Prescription.prescription_items)
            .selectinload(PrescriptionItem.medicines),

            selectinload(Patient.prescriptions),

            selectinload(Patient.documents),

            selectinload(Patient.invoices),

            selectinload(Patient.pharmacy_bills),

            selectinload(Patient.dispense_records)
        )
    )

    if len(identifier) == 36 and identifier.count("-") == 4:
        return query.filter(Patient.id == identifier).first()

    return query.filter(Patient.code == identifier).first()


def get_all_patients(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Patient)
        .options(

            selectinload(Patient.appointments),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.diagnoses),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.clinical_notes),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.vitals),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.treatment_plans),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.doctors),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.examinations),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.follow_ups),

            selectinload(Patient.visits)
            .selectinload(PatientVisit.prescriptions)
            .selectinload(Prescription.prescription_items)
            .selectinload(PrescriptionItem.medicines),

            selectinload(Patient.prescriptions),

            selectinload(Patient.documents),

            selectinload(Patient.invoices),

            selectinload(Patient.pharmacy_bills),

            selectinload(Patient.dispense_records)
        )
        .offset(skip)
        .limit(limit)
        .all()
    )