from flask import Blueprint, render_template, request, redirect, url_for
from models import User

# Blueprintの作成
user_bp = Blueprint('user', __name__, url_prefix='/users')


def parse_school_year(value):
    # 学年は数字でなければ None にする（画面を落とさないため）
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def validate_user(nickname, school_year, exclude_id=None):
    # ニックネームは1〜8文字、学年は1〜4、ニックネームの重複は不可
    if not 1 <= len(nickname) <= 8:
        return 'ニックネームは1〜8文字で入力してください。'
    if school_year not in (1, 2, 3, 4):
        return '学年は1〜4から選んでください。'
    existing = User.get_or_none(User.nickname == nickname)
    if existing and existing.id != exclude_id:
        return 'そのニックネームはすでに使われています。'
    return None


@user_bp.route('/')
def list():

    # データ取得
    users = User.select()

    return render_template('user_list.html', title='ユーザー一覧', items=users)


@user_bp.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':
        nickname = request.form.get('nickname', '').strip()
        school_year = parse_school_year(request.form.get('school_year'))
        error = validate_user(nickname, school_year)
        if error:
            return render_template('user_add.html', error=error,
                                   nickname=nickname, school_year=school_year)
        User.create(nickname=nickname, school_year=school_year)
        return redirect(url_for('user.list'))

    return render_template('user_add.html')


@user_bp.route('/edit/<int:user_id>', methods=['GET', 'POST'])
def edit(user_id):
    user = User.get_or_none(User.id == user_id)
    if not user:
        return redirect(url_for('user.list'))

    if request.method == 'POST':
        nickname = request.form.get('nickname', '').strip()
        school_year = parse_school_year(request.form.get('school_year'))
        error = validate_user(nickname, school_year, exclude_id=user.id)
        if error:
            return render_template('user_edit.html', user=user, error=error,
                                   nickname=nickname, school_year=school_year)
        user.nickname = nickname
        user.school_year = school_year
        user.save()
        return redirect(url_for('user.list'))

    return render_template('user_edit.html', user=user)