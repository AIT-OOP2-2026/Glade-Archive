from .user import user_bp
from .product import product_bp
from .subject import subject_bp
from .grade import grade_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  product_bp,
  subject_bp,
  grade_bp
]
