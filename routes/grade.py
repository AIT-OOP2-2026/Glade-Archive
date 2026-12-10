from flask import Blueprint, render_template, request, redirect, url_for
from models import Grade, User, Product

# Blueprintの作成
grade_bp = Blueprint('grade', __name__, url_prefix='/grades')


@grade_bp.route('/')
def list():
    grades = Grade.select()
    return render_template('grade_list.html', title='成績一覧', items=grades)


@grade_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        subject_id = request.form['subject_id']
        rate = request.form['rate']
        Grade.create(user=user_id, subject=subject_id, rate=rate)
        return redirect(url_for('grade.list'))
    
    users = User.select()
    products = Product.select()
    return render_template('grade_add.html', users=users, products=products)


@grade_bp.route('/edit/<int:grade_id>', methods=['GET', 'POST'])
def edit(grade_id):
    grade = Grade.get_or_none(Grade.id == grade_id)
    if not grade:
        return redirect(url_for('grade.list'))

    if request.method == 'POST':
        grade.user = request.form['user_id']
        grade.subject = request.form['subject_id']
        grade.rate = request.form['rate']
        grade.save()
        return redirect(url_for('grade.list'))

    users = User.select()
    products = Product.select()
    return render_template('grade_edit.html', grade=grade, users=users, products=products)
