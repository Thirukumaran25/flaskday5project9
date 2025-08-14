from flask import Flask, render_template, redirect, url_for, request
from models import db, Application
from forms import ApplicationForm, StatusForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change_this_to_a_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///applications.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET'])
def index():
    status_filter = request.args.get('status', 'all')
    if status_filter == 'all':
        applications = Application.query.all()
    else:
        applications = Application.query.filter_by(status=status_filter).all()
    return render_template('index.html', applications=applications, selected_status=status_filter)

@app.route('/add', methods=['GET', 'POST'])
def add_application():
    form = ApplicationForm()
    if form.validate_on_submit():
        app_entry = Application(
            name=form.name.data,
            email=form.email.data,
            job_title=form.job_title.data,
            status='applied'
        )
        db.session.add(app_entry)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_application.html', form=form)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_status(id):
    app_entry = Application.query.get_or_404(id)
    form = StatusForm(obj=app_entry)
    if form.validate_on_submit():
        app_entry.status = form.status.data
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit_status.html', form=form, application=app_entry)

@app.route('/delete/<int:id>')
def delete_application(id):
    app_entry = Application.query.get_or_404(id)
    db.session.delete(app_entry)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
