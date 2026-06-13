from flask import Blueprint, make_response

import csv
import io

from models.patient import Patient

export_bp = Blueprint(
    "export_bp",
    __name__
)


@export_bp.route("/export/patients", methods=["GET"])
def export_patients():

    patients = Patient.query.all()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Name",
        "DOB",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Prediction",
        "Remarks"
    ])

    for patient in patients:

        writer.writerow([
            patient.id,
            patient.full_name,
            patient.dob,
            patient.email,
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol,
            patient.prediction,
            patient.remarks
        ])

    response = make_response(
        output.getvalue()
    )

    response.headers[
        "Content-Disposition"
    ] = "attachment; filename=patients.csv"

    response.headers[
        "Content-Type"
    ] = "text/csv"

    return response