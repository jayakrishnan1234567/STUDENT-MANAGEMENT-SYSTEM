from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError

from config import Config
from extensions import db, csrf
from models import Student
from forms import StudentForm


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    csrf.init_app(app)

    with app.app_context():
        db.create_all()

    register_routes(app)
    return app


def register_routes(app):

    @app.route('/')
    def index():
        search = request.args.get('search', '').strip()
        year = request.args.get('year', '')

        query = Student.query
        if search:
            like = f"%{search}%"
            query = query.filter(
                or_(
                    Student.first_name.ilike(like),
                    Student.last_name.ilike(like),
                    Student.roll_number.ilike(like),
                    Student.email.ilike(like),
                )
            )
        if year:
            query = query.filter(Student.year_of_study == int(year))

        students = query.order_by(Student.id.desc()).all()

        stats = {
            'total': Student.query.count(),
            'year1': Student.query.filter_by(year_of_study=1).count(),
            'year2': Student.query.filter_by(year_of_study=2).count(),
            'senior': Student.query.filter(Student.year_of_study.in_([3, 4])).count(),
        }

        return render_template(
            'index.html', students=students, stats=stats, search=search, year=year
        )

    @app.route('/students/new', methods=['GET', 'POST'])
    def new_student():
        form = StudentForm()
        if form.validate_on_submit():
            student = Student()
            form.populate_obj(student)
            db.session.add(student)
            try:
                db.session.commit()
                flash('Student record created.', 'success')
                return redirect(url_for('index'))
            except IntegrityError:
                db.session.rollback()
                flash('That roll number or email is already in use.', 'error')
        return render_template('student_form.html', form=form, is_edit=False)

    @app.route('/students/<int:student_id>/edit', methods=['GET', 'POST'])
    def edit_student(student_id):
        student = Student.query.get_or_404(student_id)
        form = StudentForm(obj=student)
        if form.validate_on_submit():
            form.populate_obj(student)
            try:
                db.session.commit()
                flash('Student record updated.', 'success')
                return redirect(url_for('index'))
            except IntegrityError:
                db.session.rollback()
                flash('That roll number or email is already in use.', 'error')
        return render_template('student_form.html', form=form, is_edit=True, student=student)

    @app.route('/students/<int:student_id>/delete', methods=['POST'])
    def delete_student(student_id):
        student = Student.query.get_or_404(student_id)
        db.session.delete(student)
        db.session.commit()
        flash('Student record deleted.', 'info')
        return redirect(url_for('index'))


app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
