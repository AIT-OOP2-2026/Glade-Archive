from .user import user_bp
from .product import product_bp
from .grade import grade_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  product_bp,
  grade_bp
]
