"""
Script to update admin email and password in the database.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app import app
from models import db, User

with app.app_context():
    admin = User.query.filter_by(role='admin').first()
    if admin:
        admin.email = 'vivek1307ktm@gmail.com'
        admin.name = 'Vivek Admin'
        admin.set_password('vivek1307')
        db.session.commit()
        print(f"✅ Admin updated!")
        print(f"   Email: {admin.email}")
        print(f"   Name : {admin.name}")
        print(f"   Password updated to: vivek1307")
    else:
        print("❌ No admin found. Creating one...")
        admin = User(name='Vivek Admin', email='vivek1307ktm@gmail.com', role='admin')
        admin.set_password('vivek1307')
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin created!")
