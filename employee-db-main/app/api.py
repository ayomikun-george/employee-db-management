from flask import Blueprint, request, jsonify
from app.database import db
from app.models import Employee
from app.forms import EmployeeForm


def employee_to_dict(employee):
    """Serialize an Employee instance to a dictionary."""
    return {
        'id': employee.id,
        'name': employee.name,
        'email': employee.email,
        'department': employee.department,
        'job_title': employee.job_title,
        'salary': "{:.2f}".format(employee.salary) if employee.salary is not None else None,
        'phone_number': employee.phone_number,
        'hire_date': employee.hire_date.isoformat() if employee.hire_date is not None else None,
        'created_at': employee.created_at.isoformat() if employee.created_at is not None else None,
    }


api = Blueprint('api', __name__, url_prefix='/api')


@api.route('/employees', methods=['GET'])
def get_employees():
    """Retrieve all employees with pagination."""
    page = request.args.get('page', 1, type=int)
    pagination = Employee.query.paginate(page=page, per_page=10, error_out=False)
    return jsonify({
        'employees': [employee_to_dict(e) for e in pagination.items],
        'page': pagination.page,
        'pages': pagination.pages,
        'total': pagination.total,
    })


@api.route('/employees', methods=['POST'])
def create_employee():
    """Create a new employee."""
    form = EmployeeForm(request.form, meta={'csrf': False})
    if form.validate():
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
        return jsonify(employee_to_dict(employee)), 201
    return jsonify({"errors": form.errors}), 400


@api.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    """Update an existing employee."""
    employee = db.session.get(Employee, id)
    if employee is None:
        return jsonify({"error": "Employee not found"}), 404
    
    form = EmployeeForm(request.form, meta={'csrf': False})
    form.employee_id = employee.id
    if form.validate():
        employee.name = form.name.data
        employee.email = form.email.data
        employee.department = form.department.data
        employee.job_title = form.job_title.data
        employee.salary = form.salary.data
        employee.phone_number = form.phone_number.data
        employee.hire_date = form.hire_date.data
        db.session.commit()
        return jsonify(employee_to_dict(employee)), 200
    return jsonify({"errors": form.errors}), 400


@api.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    """Delete an employee."""
    employee = db.session.get(Employee, id)
    if employee is None:
        return jsonify({"error": "Employee not found"}), 404
    
    db.session.delete(employee)
    db.session.commit()
    return jsonify({"message": "Employee deleted."}), 200
