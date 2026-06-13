from app import app
from extensions import db
from models.patient import Patient

from ml.predictor import predict_health_risk
from ml.remarks import generate_remark


with app.app_context():

    patients = Patient.query.all()

    for patient in patients:

        prediction = predict_health_risk(
            patient.glucose,
            patient.haemoglobin,
            patient.cholesterol
        )

        remarks = generate_remark(prediction)

        patient.prediction = prediction
        patient.remarks = remarks

    db.session.commit()

    print("All patient predictions updated successfully!")