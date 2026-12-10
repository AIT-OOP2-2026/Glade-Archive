from flask import Blueprint, render_template, request, redirect, url_for
from models import Subject

# Blueprintの作成
subject_bp = Blueprint('subject', __name__, url_prefix='/subjects')

CREDIT_CHOICES = [1, 2, 3]


@subject_bp.route('/')
def list():
    subjects = Subject.select()
    return render_template('subject_list.html', title='教科一覧', items=subjects)


@subject_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name'].strip()
        credits = request.form.get('credits', type=int)
        if not name or credits not in CREDIT_CHOICES:
            return render_template('subject_add.html', choices=CREDIT_CHOICES,
                                   error='教科名と単位数（1〜3）を正しく入力してください'), 400
        Subject.create(name=name, credits=credits)
        return redirect(url_for('subject.list'))

    return render_template('subject_add.html', choices=CREDIT_CHOICES)


@subject_bp.route('/edit/<int:subject_id>', methods=['GET', 'POST'])
def edit(subject_id):
    subject = Subject.get_or_none(Subject.id == subject_id)
    if not subject:
        return redirect(url_for('subject.list'))

    if request.method == 'POST':
        name = request.form['name'].strip()
        credits = request.form.get('credits', type=int)
        if not name or credits not in CREDIT_CHOICES:
            return render_template('subject_edit.html', subject=subject, choices=CREDIT_CHOICES,
                                   error='教科名と単位数（1〜3）を正しく入力してください'), 400
        subject.name = name
        subject.credits = credits
        subject.save()
        return redirect(url_for('subject.list'))

    return render_template('subject_edit.html', subject=subject, choices=CREDIT_CHOICES)
