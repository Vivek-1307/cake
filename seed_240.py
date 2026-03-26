import os
import random
import sys
sys.path.insert(0, os.path.dirname(__file__))

from app import app
from models import db, Product

BROWNIES = [
    "Classic Chocolate Brownie", "Fudge Brownie", "Walnut Brownie", "Dark Chocolate Brownie", 
    "Milk Chocolate Brownie", "White Chocolate Brownie", "Oreo Brownie", "KitKat Brownie", 
    "Nutella Brownie", "Peanut Butter Brownie", "Almond Brownie", "Cashew Brownie", 
    "Hazelnut Brownie", "Triple Chocolate Brownie", "Chocolate Chip Brownie", "Caramel Brownie", 
    "Salted Caramel Brownie", "Mocha Brownie", "Coffee Brownie", "Mint Chocolate Brownie", 
    "Raspberry Brownie", "Strawberry Brownie", "Blueberry Brownie", "Cherry Brownie", 
    "Mango Brownie", "Orange Zest Brownie", "Coconut Brownie", "Coconut Fudge Brownie", 
    "S'mores Brownie", "Lava Brownie", "Cheesecake Brownie", "Marble Brownie", "Red Velvet Brownie", 
    "Butterscotch Brownie", "Biscoff Brownie", "Choco Lava Nut Brownie", "Pistachio Brownie", 
    "Black Forest Brownie", "Double Fudge Brownie", "Chocolate Almond Fudge Brownie", "Crunchy Brownie", 
    "Crispy Brownie", "Chocolate Marshmallow Brownie", "Tiramisu Brownie", "Belgian Chocolate Brownie", 
    "Cocoa Supreme Brownie", "Brownie with Ice Cream", "Brownie with Ganache", "Royal Chocolate Brownie", 
    "Premium Fudge Brownie", "Brownie Bites", "Brownie Squares", "Brownie Slab", "Brownie Delight", 
    "Brownie Tower", "Chocolate Truffle Brownie", "Brownie with Sprinkles", "Choco Chip Fudge Brownie", 
    "Classic Cocoa Brownie", "Brownie Indulgence", "Royal Walnut Brownie", "Brownie Supreme", 
    "Melted Chocolate Brownie", "Chocolate Dream Brownie", "Gooey Fudge Brownie", "Rich Cocoa Brownie", 
    "Signature Brownie", "Golden Caramel Brownie", "Chocolate Heaven Brownie", "Brownie Bliss"
]

CAKES = [
    "Chocolate Truffle Cake", "Chocolate Fudge Cake", "Dark Chocolate Cake", "Belgian Chocolate Cake", 
    "Chocolate Ganache Cake", "Chocolate Almond Cake", "Chocolate Hazelnut Cake", "Chocolate Oreo Cake", 
    "Chocolate KitKat Cake", "Chocolate Nutella Cake", "Classic Vanilla Cake", "Vanilla Buttercream Cake", 
    "Vanilla Almond Cake", "Vanilla Strawberry Cake", "Vanilla Pineapple Cake", "Vanilla Fruit Cake", 
    "Vanilla Chocolate Chip Cake", "Vanilla Cream Cake", "Vanilla Caramel Cake", "Vanilla Honey Cake", 
    "Strawberry Cake", "Blueberry Cake", "Mango Cake", "Pineapple Cake", "Black Forest Cake", 
    "White Forest Cake", "Mixed Fruit Cake", "Kiwi Cake", "Lychee Cake", "Orange Cake", "Red Velvet Cake", 
    "Butterscotch Cake", "Biscoff Cake", "Tiramisu Cake", "Ferrero Rocher Cake", "Rasmalai Cake", 
    "Caramel Delight Cake", "Coffee Mocha Cake", "Chocolate Caramel Cake", "Royal Dry Fruit Cake", 
    "Choco Lava Cake", "Chocolate Mud Cake", "Chocolate Drip Cake", "Chocolate Layer Cake", 
    "Chocolate Crunch Cake", "Chocolate Cream Cake", "Chocolate Walnut Cake", "Chocolate Truffle Deluxe Cake", 
    "Chocolate Royal Cake", "Chocolate Bliss Cake", "Pista Cake", "Kesar Pista Cake", "Badam Cake", 
    "Dry Fruit Cake", "Honey Almond Cake", "Cashew Cake", "Dates Cake", "Carrot Cake", "Banana Walnut Cake", 
    "Coconut Cake", "Rainbow Cake", "Pinata Cake", "Pull Me Cake", "Explosion Cake", "Heart Shape Cake", 
    "Photo Cake", "Designer Cake", "Theme Cake", "Cartoon Cake", "Princess Cake", "Wedding Cake", 
    "Engagement Cake", "Anniversary Cake", "Birthday Cake", "Baby Shower Cake", "Gender Reveal Cake", 
    "Corporate Cake", "Fondant Cake", "Luxury Gold Cake", "Floral Cake", "KitKat Gems Cake", 
    "Oreo Cream Cake", "Snickers Cake", "Mars Chocolate Cake", "Dairy Milk Silk Cake", "Nutella Ferrero Cake", 
    "Chocolate Peanut Butter Cake", "Triple Layer Cake", "Classic Sponge Cake", "Royal Celebration Cake", 
    "Chocolate Raspberry Cake", "Lemon Chiffon Cake", "Matcha Green Tea Cake", "Peach Melba Cake", 
    "Opera Cake", "Sacher Torte", "Hazelnut Praline Cake", "White Chocolate Raspberry Cake", 
    "Espresso Chocolate Cake", "Dulce de Leche Cake"
]

BENTOS = [
    "Mini Chocolate Bento", "Mini Vanilla Bento", "Mini Red Velvet Bento", "Mini Butterscotch Bento", 
    "Mini Strawberry Bento", "Mini Mango Bento", "Mini Pineapple Bento", "Mini Black Forest Bento", 
    "Mini White Forest Bento", "Mini Blueberry Bento", "Mini Oreo Bento", "Mini KitKat Bento", 
    "Mini Nutella Bento", "Mini Ferrero Bento", "Mini Biscoff Bento", "Mini Rasmalai Bento", 
    "Mini Pista Bento", "Mini Caramel Bento", "Mini Coffee Bento", "Mini Choco Truffle Bento", 
    "Birthday Bento Cake", "Anniversary Bento Cake", "Love Theme Bento Cake", "Thank You Bento Cake", 
    "Best Friend Bento Cake", "Miss You Bento Cake", "Sorry Bento Cake", "Congratulations Bento Cake", 
    "Good Luck Bento Cake", "Welcome Bento Cake", "Heart Shape Bento Cake", "Round Cute Bento Cake", 
    "Square Bento Cake", "Pastel Bento Cake", "Floral Bento Cake", "Minimalist Bento Cake", 
    "Aesthetic Bento Cake", "Korean Style Bento Cake", "Cartoon Bento Cake", "Emoji Bento Cake", 
    "Photo Bento Cake", "Name Bento Cake", "Number Bento Cake", "Couple Bento Cake", "Kids Bento Cake", 
    "Princess Bento Cake", "Superhero Bento Cake", "Cute Teddy Bento Cake", "Mini Celebration Bento Cake", 
    "Custom Message Bento Cake"
]

CUSTOMS = [
    "Photo Print Cake", "Name Printed Cake", "Number Cake", "Alphabet Cake", "Theme Cake", 
    "Wedding Cake", "Engagement Cake", "Baby Shower Cake", "Gender Reveal Cake", "Kids Cartoon Cake", 
    "Superhero Cake", "Princess Cake", "3-Tier Wedding Cake", "Corporate Logo Cake", "Designer Fondant Cake", 
    "Luxury Gold Cake", "Floral Designer Cake", "Custom Message Cake", "Theme Party Cake", 
    "Grand Celebration Cake"
]

image_urls = {
    "Cake": [
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&q=80",
        "https://images.unsplash.com/photo-1557925923-33b251dc3296?w=800&q=80",
        "https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80",
        "https://images.unsplash.com/photo-1588195538326-c5b1e9f6f5b4?w=800&q=80",
        "https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80",
        "https://images.unsplash.com/photo-1535141192574-5d4897c12636?w=800&q=80",
        "https://images.unsplash.com/photo-1627834377411-8da5f4f09de8?w=800&q=80"
    ],
    "Brownie": [
        "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=800&q=80",
        "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=800&q=80",
        "https://images.unsplash.com/photo-1587314168485-3236d6710814?w=800&q=80",
        "https://images.unsplash.com/photo-1600891964092-4316c288032e?w=800&q=80"
    ],
    "Bento": [
        "https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?w=800&q=80",
        "https://images.unsplash.com/photo-1614707267537-b85aaf00c4b7?w=800&q=80",
        "https://images.unsplash.com/photo-1519340333755-56e9c1d04579?w=800&q=80",
        "https://images.unsplash.com/photo-1622621746668-38bc86134b2f?w=800&q=80"
    ],
    "Custom": [
        "https://images.unsplash.com/photo-1535254973040-607b474cb50d?w=800&q=80",
        "https://images.unsplash.com/photo-1559553156-2e97137ea163?w=800&q=80",
        "https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=800&q=80",
        "https://images.unsplash.com/photo-1623334044303-241021148842?w=800&q=80"
    ]
}

def generate_items():
    items = []
    # 70 Brownies
    for name in BROWNIES:
        items.append({
            "product_name": name,
            "category": "Brownie",
            "price": random.randint(30, 80) * 10,  # 300 to 800
            "description": f"Freshly baked rich {name.lower()} with premium ingredients.",
            "egg_type": "Eggless",
            "available": True,
            "stock_quantity": random.randint(10, 50),
            "weight": "1/2kg",
            "image_url": random.choice(image_urls["Brownie"])
        })
    
    # 100 Cakes
    for name in CAKES:
        items.append({
            "product_name": name,
            "category": "Cake",
            "price": random.randint(45, 120) * 10,
            "description": f"Delicious {name.lower()} layered to perfection.",
            "egg_type": "Eggless",
            "available": True,
            "stock_quantity": random.randint(5, 30),
            "weight": "1kg",
            "image_url": random.choice(image_urls["Cake"])
        })
        
    # 50 Bentos
    for name in BENTOS:
        items.append({
            "product_name": name,
            "category": "Bento",
            "price": random.randint(25, 45) * 10,
            "description": f"Cute miniature {name.lower()} perfect for gifting.",
            "egg_type": "Eggless",
            "available": True,
            "stock_quantity": random.randint(10, 40),
            "weight": "1/2kg",
            "image_url": random.choice(image_urls["Bento"])
        })
        
    # 20 Customs
    for name in CUSTOMS:
        items.append({
            "product_name": name,
            "category": "Custom",
            "price": random.randint(99, 250) * 10,
            "description": f"Premium {name.lower()} designed specifically for your sweet moments.",
            "egg_type": "Eggless",
            "available": True,
            "stock_quantity": random.randint(2, 10),
            "weight": "2kg",
            "image_url": random.choice(image_urls["Custom"])
        })
    
    return items

with app.app_context():
    new_items = generate_items()
    count = 0
    for item in new_items:
        existing = Product.query.filter_by(product_name=item["product_name"]).first()
        if not existing:
            p = Product(**item)
            db.session.add(p)
            count += 1
    
    db.session.commit()
    print(f"✅ Successfully seeded {count} new bakery products into the database!")
