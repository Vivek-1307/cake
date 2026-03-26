import os
import uuid
import secrets
from datetime import datetime
from functools import wraps
from flask import Flask, jsonify, request, g
from flask_cors import CORS
from models import db, Product, Order, User
from werkzeug.security import generate_password_hash

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
# Enable CORS for the frontend port
CORS(app, resources={r"/api/*": {
    "origins": "*",
    "methods": ["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    "allow_headers": ["Content-Type", "Authorization"]
}})

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'royal_cakes.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Authentication logic
def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({"error": "Unauthorized"}), 401
        
        token = auth_header.split(' ')[1]
        user = User.query.filter_by(session_token=token, role='admin').first()
        
        if not user:
            return jsonify({"error": "Unauthorized or not admin"}), 403
            
        return f(*args, **kwargs)
    return decorated

@app.before_request
def get_user_from_token():
    auth_header = request.headers.get('Authorization')
    if auth_header and auth_header.startswith('Bearer '):
        token = auth_header.split(' ')[1]
        g.user = User.query.filter_by(session_token=token).first()
    else:
        g.user = None

# Create tables
with app.app_context():
    db.create_all()
    # Create professional admin if not exists
    # Use environment variables for production security
    admin_email = os.environ.get('ADMIN_EMAIL', 'vivek1307ktm@gmail.com')
    admin_password = os.environ.get('ADMIN_PASSWORD', 'vivek1307')
    
    if not User.query.filter_by(role='admin').first():
        admin = User(
            name='Royal Cake Admin',
            email=admin_email,
            role='admin'
        )
        admin.set_password(admin_password)
        db.session.add(admin)
        db.session.commit()
        print(f"Created professional admin: {admin_email}")

# ================= AUTH API =================

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.json
    email = data.get('username') or data.get('email')
    password = data.get('password')
    
    # Check simple fallback
    if email and not email.endswith('@admin.com') and not '@' in email:
        email = f"{email}@admin.com"

    user = User.query.filter_by(email=email).first()
    
    if user and user.check_password(password):
        if user.role != 'admin':
            return jsonify({"error": "Access denied. Admin role required."}), 403
            
        token = secrets.token_hex(32)
        user.session_token = token
        db.session.commit()
        
        return jsonify({
            "id": user.id,
            "username": user.email,
            "token": token,
            "loggedIn": True
        }), 200
        
    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/api/admin/logout', methods=['POST'])
@admin_required
def admin_logout():
    auth_header = request.headers.get('Authorization')
    token = auth_header.split(' ')[1]
    user = User.query.filter_by(session_token=token).first()
    if user:
        user.session_token = None
        db.session.commit()
    return jsonify({"message": "Logged out"}), 200

@app.route('/api/admin/verify', methods=['GET'])
@admin_required
def admin_verify():
    auth_header = request.headers.get('Authorization')
    token = auth_header.split(' ')[1]
    user = User.query.filter_by(session_token=token).first()
    return jsonify({
        "valid": True, 
        "role": "admin",
        "email": user.email,
        "name": user.name
    })

@app.route('/api/admin/update-profile', methods=['PATCH'])
@admin_required
def admin_update_profile():
    data = request.json
    auth_header = request.headers.get('Authorization')
    token = auth_header.split(' ')[1]
    user = User.query.filter_by(session_token=token).first()
    
    if 'email' in data:
        # Check if email already exists
        existing = User.query.filter_by(email=data['email']).first()
        if existing and existing.id != user.id:
            return jsonify({"error": "Email already in use"}), 400
        user.email = data['email']
    
    if 'name' in data:
        user.name = data['name']
        
    if 'password' in data and data['password']:
        user.set_password(data['password'])
        
    db.session.commit()
    return jsonify({"message": "Profile updated successfully"})

# ================= PRODUCTS API =================

@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.order_by(Product.created_at.desc()).all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/products/<string:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@app.route('/api/products', methods=['POST'])
@admin_required
def create_product():
    data = request.json
    try:
        new_product = Product(
            product_name=data.get('product_name') or data.get('name'),
            category=data.get('category'),
            price=float(data.get('price')),
            description=data.get('description'),
            image_url=data.get('image_url'),
            stock_quantity=data.get('stock_quantity', 0),
            egg_type=data.get('egg_type', 'Eggless'),
            available=data.get('available', True),
            weight=data.get('weight', '1/2kg')
        )
        db.session.add(new_product)
        db.session.commit()
        return jsonify(new_product.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/products/<string:product_id>', methods=['PUT', 'PATCH'])
@admin_required
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.json
    try:
        if 'product_name' in data or 'name' in data:
            product.product_name = data.get('product_name') or data.get('name')
        if 'category' in data:
            product.category = data.get('category')
        if 'price' in data:
            product.price = float(data.get('price'))
        if 'description' in data:
            product.description = data.get('description')
        if 'image_url' in data:
            product.image_url = data.get('image_url')
        if 'stock_quantity' in data:
            product.stock_quantity = data.get('stock_quantity')
        if 'egg_type' in data:
            product.egg_type = data.get('egg_type')
        if 'available' in data:
            product.available = data.get('available')
        if 'weight' in data:
            product.weight = data.get('weight')
            
        db.session.commit()
        return jsonify(product.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/products/<string:product_id>', methods=['DELETE'])
@admin_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    try:
        db.session.delete(product)
        db.session.commit()
        return jsonify({"message": "Product deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

# ================= ORDERS API =================

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    try:
        new_order = Order(
            customer_name=data.get('customer_name') or data.get('customerName'),
            phone=data.get('phone'),
            address=data.get('address'),
            total_amount=data.get('total_amount') or data.get('total_price') or data.get('totalAmount', 0),
            items=data.get('items'),
            status='pending',
            egg_preference=data.get('eggPreference'),
            notes=data.get('notes')
        )
        db.session.add(new_order)
        db.session.commit()
        return jsonify({"message": "Order created successfully", "order_id": new_order.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/orders', methods=['GET'])
@admin_required
def get_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    # match frontend expected data "total_price" and "order_status" and "created_at"
    result = []
    for o in orders:
        d = o.to_dict()
        d['total_price'] = d['total_amount']
        d['order_status'] = d['status'].lower()
        result.append(d)
    return jsonify(result)

@app.route('/api/orders/<string:order_id>/status', methods=['PATCH'])
@admin_required
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    data = request.json
    try:
        order.status = data.get('status') or data.get('order_status', order.status)
        db.session.commit()
        d = order.to_dict()
        d['total_price'] = d['total_amount']
        d['order_status'] = d['status'].lower()
        return jsonify(d)
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

# ================= USERS & STATS API =================

@app.route('/api/admin/users', methods=['GET'])
@admin_required
def get_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return jsonify([u.to_dict() for u in users])

@app.route('/api/admin/users/<string:user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.email == 'admin@example.com':
        return jsonify({"error": "Cannot delete primary admin"}), 400
    try:
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "User deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/customers', methods=['GET'])
@admin_required
def get_customers():
    # Extract unique customers by phone number
    orders = Order.query.order_by(Order.created_at.desc()).all()
    customers_map = {}
    for o in orders:
        if o.phone not in customers_map:
            customers_map[o.phone] = {
                "id": o.id, # use latest order id as a dummy customer id
                "name": o.customer_name,
                "phone": o.phone,
                "address": o.address,
                "created_at": o.created_at.isoformat() if o.created_at else None
            }
    return jsonify(list(customers_map.values()))


@app.route('/api/admin/stats', methods=['GET'])
@admin_required
def get_stats():
    total_products = Product.query.count()
    brownies = Product.query.filter_by(category='Brownie').count()
    cakes = Product.query.filter_by(category='Cake').count()
    bento = Product.query.filter_by(category='Bento').count()
    custom = Product.query.filter_by(category='Custom').count()
    
    total_orders = Order.query.count()
    pending_orders = Order.query.filter(Order.status.ilike('pending')).count()
    completed_orders = Order.query.filter(Order.status.ilike('delivered')).count()
    cancelled_orders = Order.query.filter(Order.status.ilike('cancelled')).count()
    
    total_revenue = db.session.query(db.func.sum(Order.total_amount)).scalar() or 0
    total_users = User.query.count()
    
    return jsonify({
        "totalProducts": total_products,
        "totalBrownies": brownies,
        "totalCakes": cakes,
        "totalBento": bento,
        "totalCustom": custom,
        "totalOrders": total_orders,
        "pendingOrders": pending_orders,
        "completedOrders": completed_orders,
        "cancelledOrders": cancelled_orders,
        "totalRevenue": total_revenue,
        "totalUsers": total_users
    })

# ================= REVIEWS API =================

@app.route('/api/reviews', methods=['GET'])
def get_public_reviews():
    product_id = request.args.get('product_id')
    query = Review.query.filter_by(is_approved=True)
    if product_id:
        query = query.filter_by(product_id=product_id)
    reviews = query.order_by(Review.created_at.desc()).all()
    return jsonify([r.to_dict() for r in reviews])

@app.route('/api/reviews', methods=['POST'])
def create_review():
    data = request.json
    try:
        new_review = Review(
            product_id=data.get('product_id'),
            customer_name=data.get('customer_name'),
            rating=int(data.get('rating', 5)),
            review_text=data.get('review_text'),
            is_approved=False
        )
        db.session.add(new_review)
        db.session.commit()
        return jsonify(new_review.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/reviews', methods=['GET'])
@admin_required
def get_all_reviews():
    reviews = Review.query.order_by(Review.created_at.desc()).all()
    return jsonify([r.to_dict() for r in reviews])

@app.route('/api/admin/reviews/<string:review_id>/approve', methods=['PATCH'])
@admin_required
def approve_review(review_id):
    review = Review.query.get_or_404(review_id)
    try:
        review.is_approved = True
        db.session.commit()
        return jsonify(review.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/reviews/<string:review_id>', methods=['DELETE'])
@admin_required
def delete_review(review_id):
    review = Review.query.get_or_404(review_id)
    try:
        db.session.delete(review)
        db.session.commit()
        return jsonify({"message": "Review deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/coupons', methods=['GET'])
@admin_required
def get_coupons():
    coupons = Coupon.query.order_by(Coupon.created_at.desc()).all()
    return jsonify([c.to_dict() for c in coupons])

@app.route('/api/admin/coupons', methods=['POST'])
@admin_required
def create_coupon():
    data = request.json
    try:
        new_coupon = Coupon(
            code=data.get('code').upper().strip(),
            discount_type=data.get('discount_type', 'percentage'),
            discount_value=float(data.get('discount_value')),
            min_order_amount=float(data.get('min_order_amount', 0)),
            max_uses=int(data['max_uses']) if data.get('max_uses') else None,
            is_active=data.get('is_active', True)
        )
        db.session.add(new_coupon)
        db.session.commit()
        return jsonify(new_coupon.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/coupons/<string:coupon_id>', methods=['PATCH', 'PUT'])
@admin_required
def update_coupon(coupon_id):
    coupon = Coupon.query.get_or_404(coupon_id)
    data = request.json
    try:
        if 'is_active' in data:
            coupon.is_active = data['is_active']
        db.session.commit()
        return jsonify(coupon.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/admin/coupons/<string:coupon_id>', methods=['DELETE'])
@admin_required
def delete_coupon(coupon_id):
    coupon = Coupon.query.get_or_404(coupon_id)
    try:
        db.session.delete(coupon)
        db.session.commit()
        return jsonify({"message": "Coupon deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/api/health', methods=['GET'])

def health_check():
    return jsonify({"status": "healthy", "service": "Royal Cake Paradise Backend"})

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')
