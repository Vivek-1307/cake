import sqlite3
import hashlib
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('C:/Users/VIVEK A/Downloads/royal-cake-paradise-63-main (1)/royal-cake-paradise-63-main/royal_cakes.db')
c = conn.cursor()

new_email = "admin@royalcakeparadise.com"
new_password = "admin"
hashed_pw = generate_password_hash(new_password)

c.execute("UPDATE user SET email = ?, password = ? WHERE role = 'admin'", (new_email, hashed_pw))

# Update products with realistic working URLs
images = {
    "Cake": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&auto=format&fit=crop",
    "Brownie": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&auto=format&fit=crop",
    "Cup Cakes": "https://images.unsplash.com/photo-1550617931-e17a7b70dce2?w=800&auto=format&fit=crop",
    "Bento": "https://images.unsplash.com/photo-1596162954151-cd9d4948eb9b?w=800&auto=format&fit=crop",
    "Custom": "https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&auto=format&fit=crop",
    "Tea Cakes": "https://images.unsplash.com/photo-1514056052883-d017fddd0426?w=800&auto=format&fit=crop",
    "Default": "https://images.unsplash.com/photo-1551024601-bec78aea704b?w=800&auto=format&fit=crop"
}

products = c.execute("SELECT id, category FROM product").fetchall()
for p in products:
    pid, cat = p
    img = images.get(cat, images["Default"])
    c.execute("UPDATE product SET image_url = ? WHERE id = ?", (img, pid))

conn.commit()
conn.close()
print("Successfully updated database: Admin credentials set to admin@royalcakeparadise.com / admin, and all product pictures updated.")
