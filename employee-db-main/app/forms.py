from datetime import date
from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, DateField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional, NumberRange, ValidationError
from .models import Employee


class EmployeeForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    department = StringField('Department', validators=[Optional(), Length(max=100)])
    job_title = StringField('Job Title', validators=[Optional(), Length(max=100)])
    salary = DecimalField('Salary', validators=[Optional(), NumberRange(min=0)], places=2)
    phone_number = StringField('Phone Number', validators=[Optional(), Length(max=20)])
    hire_date = DateField('Hire Date', validators=[Optional()])
    submit = SubmitField('Submit')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.employee_id = None
    
    def validate_hire_date(self, field):
        if field.data is not None:
            if field.data > date.today():
                raise ValidationError('Hire date cannot be in the future.')
    
    def validate_email(self, field):
        employee = Employee.query.filter_by(email=field.data).first()
        if employee is not None:
            if self.employee_id is None or employee.id != self.employee_id:
                raise ValidationError('Email address is already in use.')
