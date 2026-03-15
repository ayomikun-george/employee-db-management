from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_wtf import FlaskForm
from flask_login import login_required, login_user, logout_user
from app.database import db
from app.models import Employee
from app.forms import EmployeeForm
from app import AdminUser


main = Blueprint('main', __name__)


@main.route('/')
@login_required
def index():
    """Redirect to employee list."""
    return redirect(url_for('main.employee_list'))


@main.route('/employees')
@login_required
def employee_list():
    """List all employees with pagination."""
    page = request.args.get('page', 1, type=int)
    pagination = Employee.query.paginate(page=page, per_page=10, error_out=False)
    return render_template('employees/index.html', pagination=pagination)


@main.route('/employees/new', methods=['GET', 'POST'])
@login_required
def new_employee():
    """Show form to create a new employee or handle form submission."""
    form = EmployeeForm()
    if form.validate_on_submit():
        employee = Employee(
            name=form.name.data,
            email=form.email.data,
            department=form.department.data,
            job_title=form.job_title.data,
            salary=form.salary.data,
            phone_number=form.phone_number.data,
            hire_date=form.hire_date.data,
        )
        db.session.add(employee)
        db.session.commit()
        flash("Employee added successfully.", "success")
        return redirect(url_for('main.employee_list'))
    return render_template('employees/form.html', form=form, mode='add')


@main.route('/employees/<int:id>/edit')
@login_required
def edit_employee(id):
    """Show form to edit an employee."""
    employee = db.get_or_404(Employee, id)
    form = EmployeeForm(obj=employee)
    return render_template('employees/form.html', form=form, mode='edit', employee=employee)


@main.route('/employees/<int:id>/edit', methods=['POST'])
@login_required
def update_employee(id):
    """Update an existing employee from form submission."""
    employee = db.get_or_404(Employee, id)
    form = EmployeeForm()
    form.employee_id = employee.id
    if form.validate_on_submit():
        employee.name = form.name.data
        employee.email = form.email.data
        employee.department = form.department.data
        employee.job_title = form.job_title.data
        employee.salary = form.salary.data
        employee.phone_number = form.phone_number.data
        employee.hire_date = form.hire_date.data
        db.session.commit()
        flash("Employee updated successfully.", "success")
        return redirect(url_for('main.employee_list'))
    return render_template('employees/form.html', form=form, mode='edit', employee=employee)


@main.route('/employees/<int:id>/delete')
@login_required
def delete_employee(id):
    """Show delete confirmation page."""
    employee = db.get_or_404(Employee, id)
    form = FlaskForm()
    return render_template('employees/delete.html', employee=employee, form=form)


@main.route('/employees/<int:id>/delete', methods=['POST'])
@login_required
def confirm_delete_employee(id):
    """Delete an employee."""
    employee = db.get_or_404(Employee, id)
    db.session.delete(employee)
    db.session.commit()
    flash("Employee deleted.", "success")
    return redirect(url_for('main.employee_list'))


@main.route('/login', methods=['GET', 'POST'])
def login():
    """Handle login page and authentication."""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == current_app.config['ADMIN_USERNAME'] and password == current_app.config['ADMIN_PASSWORD']:
            login_user(AdminUser())
            return redirect(url_for('main.employee_list'))
        else:
            flash('Invalid username or password.', 'error')
    return render_template('auth/login.html')


@main.route('/logout', methods=['POST'])
def logout():
    """Handle logout."""
    logout_user()
    return redirect(url_for('main.login'))
