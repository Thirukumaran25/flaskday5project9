from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class ApplicationForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    job_title = StringField("Job Title", validators=[DataRequired(), Length(max=150)])
    submit = SubmitField("Submit")

class StatusForm(FlaskForm):
    status = SelectField("Status", choices=[
        ("applied", "Applied"),
        ("shortlisted", "Shortlisted"),
        ("rejected", "Rejected")
    ], validators=[DataRequired()])
    submit = SubmitField("Update")
