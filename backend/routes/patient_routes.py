from flask import Blueprint, jsonify, request

from extensions import db
from models.patient import Patient

from ml.predictor import predict_health_risk
from ml.remarks import generate_remark

from validators.patient_validator import validate_patient

patient_bp = Blueprint("patient_bp", __name__)


@patient_bp.route("/patients", methods=["POST"])
def create_patient():
    data = request.get_json() or {}
    errors = validate_patient(data)

    if errors:
        return jsonify({"errors": errors}), 400

    try:
        # Convert values defensively to ensure ML functions receive numbers
        glucose = float(data.get("glucose", 0))
        haemoglobin = float(data.get("haemoglobin", 0))
        cholesterol = float(data.get("cholesterol", 0))

        prediction = predict_health_risk(glucose, haemoglobin, cholesterol)
        remarks = generate_remark(prediction)

        patient = Patient(
            full_name=data.get("full_name"),
            dob=data.get("dob"),
            email=data.get("email"),
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            prediction=prediction,
            remarks=remarks
        )

        db.session.add(patient)
        db.session.commit()

        return jsonify({
            "message": "Patient created successfully",
            "patient": patient.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        print(f"Backend Processing Error: {str(e)}") # Check your terminal for this!
        return jsonify({"error": "Internal processor failed to run ML analytics models"}), 500


# GET ALL PATIENTS + SEARCH + FILTER
@patient_bp.route("/patients", methods=["GET"])
def get_patients():

    search = request.args.get("search")
    risk = request.args.get("risk")

    query = Patient.query

    # Search by patient name
    if search:
        query = query.filter(
            Patient.full_name.ilike(f"%{search}%")
        )

    # Filter by risk level
    if risk:
        query = query.filter(
            Patient.prediction == risk
        )

    patients = query.all()

    return jsonify([
        patient.to_dict()
        for patient in patients
    ])


# GET SINGLE PATIENT
@patient_bp.route("/patients/<int:id>", methods=["GET"])
def get_patient(id):

    patient = db.session.get(Patient, id)

    if not patient:
        return jsonify({
            "message": "Patient not found"
        }), 404

    return jsonify(patient.to_dict())


# UPDATE PATIENT
@patient_bp.route("/patients/<int:id>", methods=["PUT"])
def update_patient(id):

    patient = db.session.get(Patient, id)

    if not patient:
        return jsonify({
            "message": "Patient not found"
        }), 404

    data = request.get_json()

    patient.full_name = data.get(
        "full_name",
        patient.full_name
    )

    patient.dob = data.get(
        "dob",
        patient.dob
    )

    patient.email = data.get(
        "email",
        patient.email
    )

    patient.glucose = data.get(
        "glucose",
        patient.glucose
    )

    patient.haemoglobin = data.get(
        "haemoglobin",
        patient.haemoglobin
    )

    patient.cholesterol = data.get(
        "cholesterol",
        patient.cholesterol
    )

    # Recalculate prediction
    prediction = predict_health_risk(
        patient.glucose,
        patient.haemoglobin,
        patient.cholesterol
    )

    remarks = generate_remark(prediction)

    patient.prediction = prediction
    patient.remarks = remarks
    remarks = generate_remark(prediction)
    db.session.commit()

    return jsonify({
        "message": "Patient updated successfully",
        "patient": patient.to_dict()
    })


# DELETE PATIENT
@patient_bp.route("/patients/<int:id>", methods=["DELETE"])
def delete_patient(id):

    patient = db.session.get(Patient, id)

    if not patient:
        return jsonify({
            "message": "Patient not found"
        }), 404

    db.session.delete(patient)
    db.session.commit()

    return jsonify({
        "message": "Patient deleted successfully"
    })


# DASHBOARD STATS
@patient_bp.route("/dashboard/stats", methods=["GET"])
def dashboard_stats():

    total_patients = Patient.query.count()

    high_risk = Patient.query.filter_by(
        prediction="High Risk"
    ).count()

    moderate_risk = Patient.query.filter_by(
        prediction="Moderate Risk"
    ).count()

    low_risk = Patient.query.filter_by(
        prediction="Low Risk"
    ).count()

    return jsonify({
        "total_patients": total_patients,
        "high_risk": high_risk,
        "moderate_risk": moderate_risk,
        "low_risk": low_risk
    })
@patient_bp.route("/dashboard/chart-data", methods=["GET"])
def chart_data():

    high_risk = Patient.query.filter_by(
        prediction="High Risk"
    ).count()

    moderate_risk = Patient.query.filter_by(
        prediction="Moderate Risk"
    ).count()

    low_risk = Patient.query.filter_by(
        prediction="Low Risk"
    ).count()

    return jsonify({
        "labels": [
            "High Risk",
            "Moderate Risk",
            "Low Risk"
        ],
        "values": [
            high_risk,
            moderate_risk,
            low_risk
        ]
    })
    