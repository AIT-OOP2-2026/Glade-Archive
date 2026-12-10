from .user import user_bp
from .subject import subject_bp
from .grade import grade_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  subject_bp,
  grade_bp
]
