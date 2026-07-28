from datetime import date
from extensions import db


class Student(db.Model):
    __tablename__ = 'students'

    GENDER_LABELS = {'M': 'Male', 'F': 'Female', 'O': 'Other'}
    YEAR_LABELS = {1: '1st Year', 2: '2nd Year', 3: '3rd Year', 4: '4th Year'}

    id = db.Column(db.Integer, primary_key=True)
    roll_number = db.Column(db.String(20), unique=True, nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(1), nullable=False)
    course = db.Column(db.String(150), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)
    address = db.Column(db.Text, nullable=False)
    enrollment_date = db.Column(db.Date, default=date.today, nullable=False)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def gender_label(self):
        return self.GENDER_LABELS.get(self.gender, self.gender)

    @property
    def year_label(self):
        return self.YEAR_LABELS.get(self.year_of_study, str(self.year_of_study))

    def __repr__(self):
        return f"<Student {self.roll_number} {self.full_name}>"
