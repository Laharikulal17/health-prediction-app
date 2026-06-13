from extensions import db # Or however you import your SQLAlchemy instance

class Patient(db.Model):
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    dob = db.Column(db.String(50), nullable=False)
    glucose = db.Column(db.Float, nullable=False)
    cholesterol = db.Column(db.Float, nullable=False)
    haemoglobin = db.Column(db.Float, nullable=False)
    prediction = db.Column(db.String(50), default="Low Risk")
    remarks = db.Column(db.Text, default="") # Make sure this line exists!

    def to_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "dob": self.dob,
            "glucose": self.glucose,
            "cholesterol": self.cholesterol,
            "haemoglobin": self.haemoglobin,
            "prediction": self.prediction,
            "remarks": self.remarks
        }