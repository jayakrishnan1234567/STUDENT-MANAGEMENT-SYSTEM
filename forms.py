from flask_wtf import FlaskForm
from wtforms import StringField, DateField, SelectField, TextAreaField
from wtforms.validators import DataRequired, Email, Length


class StudentForm(FlaskForm):
    roll_number = StringField('Roll Number', validators=[DataRequired(), Length(max=20)])
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=100)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=15)])
    date_of_birth = DateField('Date of Birth', validators=[DataRequired()])
    gender = SelectField(
        'Gender',
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')],
    )
    course = StringField('Course', validators=[DataRequired(), Length(max=150)])
    year_of_study = SelectField(
        'Year of Study',
        choices=[('1', '1st Year'), ('2', '2nd Year'), ('3', '3rd Year'), ('4', '4th Year')],
        coerce=int,
    )
    address = TextAreaField('Address', validators=[DataRequired()])
