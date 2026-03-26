import os
from app import app
from models import db, Product

def seed_database():
    with app.app_context():
        # Clear existing products
        db.session.query(Product).delete()
        
        products = []
        
        # CATEGORY 1: BROWNIE VARIETIES (70 PRODUCTS)
        brownie_names = [
            "Classic Chocolate Brownie", "Fudge Brownie", "Walnut Brownie", "Dark Chocolate Brownie",
            "Milk Chocolate Brownie", "White Chocolate Brownie", "Oreo Brownie", "KitKat Brownie",
            "Nutella Brownie", "Peanut Butter Brownie", "Almond Brownie", "Cashew Brownie",
            "Hazelnut Brownie", "Triple Chocolate Brownie", "Chocolate Chip Brownie", "Caramel Brownie",
            "Salted Caramel Brownie", "Mocha Brownie", "Coffee Brownie", "Mint Chocolate Brownie",
            "Raspberry Brownie", "Strawberry Brownie", "Blueberry Brownie", "Cherry Brownie",
            "Mango Brownie", "Orange Zest Brownie", "Coconut Brownie", "Coconut Fudge Brownie",
            "S’mores Brownie", "Lava Brownie", "Cheesecake Brownie", "Marble Brownie",
            "Red Velvet Brownie", "Butterscotch Brownie", "Biscoff Brownie", "Choco Lava Nut Brownie",
            "Pistachio Brownie", "Black Forest Brownie", "Double Fudge Brownie", "Chocolate Almond Fudge Brownie",
            "Crunchy Brownie", "Crispy Brownie", "Chocolate Marshmallow Brownie", "Tiramisu Brownie",
            "Belgian Chocolate Brownie", "Cocoa Supreme Brownie", "Brownie with Ice Cream", "Brownie with Ganache",
            "Royal Chocolate Brownie", "Premium Fudge Brownie", "Brownie Bites", "Brownie Squares",
            "Brownie Slab", "Brownie Delight", "Brownie Tower", "Chocolate Truffle Brownie",
            "Brownie with Sprinkles", "Choco Chip Fudge Brownie", "Classic Cocoa Brownie", "Brownie Indulgence",
            "Royal Walnut Brownie", "Brownie Supreme", "Melted Chocolate Brownie", "Chocolate Dream Brownie",
            "Gooey Fudge Brownie", "Rich Cocoa Brownie", "Signature Brownie", "Golden Caramel Brownie",
            "Chocolate Heaven Brownie", "Brownie Bliss"
        ]
        
        for i, name in enumerate(brownie_names):
            # Varied prices: singles, boxes, premium gift packs
            prices = [150, 180, 200, 220, 250, 280, 300, 350, 400, 450,
                      500, 550, 600, 650, 700, 750, 800, 850, 180, 200,
                      250, 300, 350, 400, 450, 500, 550, 600, 650, 700,
                      150, 180, 220, 280, 320, 380, 420, 480, 550, 620,
                      150, 200, 250, 300, 350, 400, 500, 600, 700, 800,
                      180, 220, 280, 340, 400, 450, 180, 200, 250, 300,
                      180, 650, 700, 180, 200, 250, 300, 350, 400, 450]
            price = prices[i % len(prices)]
            products.append(Product(
                product_name=name,
                category="Brownie",
                price=float(price),
                description=f"Freshly baked gourmet {name.lower()}. Professional quality, rich flavor.",
                image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476c?q=80&w=800&auto=format&fit=crop",
                stock_quantity=50
            ))

        # CATEGORY 2: CAKES (100 PRODUCTS)
        cake_genres = {
            "Chocolate": ["Truffle", "Fudge", "Dark", "Belgian", "Ganache", "Almond", "Hazelnut", "Oreo", "KitKat", "Nutella", "Ferrero", "Bourbon", "Silk", "Eclair", "Zest"],
            "Vanilla": ["Classic", "Buttercream", "Almond", "Strawberry", "Pineapple", "Bean", "Velvet", "Creamy", "Soft", "Rich"],
            "Fruit": ["Strawberry", "Blueberry", "Mango", "Pineapple", "Black Forest", "Mixed Fruit", "Kiwi", "Lychee", "Orange", "Grape", "Peach", "Plum", "Berry Blast"],
            "Premium": ["Red Velvet", "Butterscotch", "Biscoff", "Tiramisu", "Rasmalai", "Caramel Delight", "Coffee Mocha", "Royal Dry Fruit", "Rainbow", "Red Diamond", "Golden Glaze"]
        }
        
        cake_names = []
        # Add basic list
        cake_names.extend([
            "Chocolate Truffle Cake", "Chocolate Fudge Cake", "Dark Chocolate Cake", "Belgian Chocolate Cake", "Chocolate Ganache Cake",
            "Chocolate Almond Cake", "Chocolate Hazelnut Cake", "Chocolate Oreo Cake", "Chocolate KitKat Cake", "Chocolate Nutella Cake",
            "Classic Vanilla Cake", "Vanilla Buttercream Cake", "Vanilla Almond Cake", "Vanilla Strawberry Cake", "Vanilla Pineapple Cake",
            "Strawberry Cake", "Blueberry Cake", "Mango Cake", "Pineapple Cake", "Black Forest Cake", "Mixed Fruit Cake", "Kiwi Cake", "Lychee Cake",
            "Red Velvet Cake", "Butterscotch Cake", "Biscoff Cake", "Tiramisu Cake", "Ferrero Rocher Cake", "Rasmalai Cake", "Caramel Delight Cake",
            "Coffee Mocha Cake", "Chocolate Caramel Cake", "Royal Dry Fruit Cake"
        ])
        
        # Fill to 100
        additional_modifiers = ["Special", "Premium", "Deluxe", "Royal", "Birthday", "Elite", "Exotic", "Signature", "Double", "Classic"]
        while len(cake_names) < 100:
            genre = list(cake_genres.keys())[len(cake_names) % len(cake_genres)]
            flavor = cake_genres[genre][len(cake_names) % len(cake_genres[genre])]
            modifier = additional_modifiers[len(cake_names) % len(additional_modifiers)]
            name = f"{modifier} {flavor} {genre} Cake"
            if name not in cake_names:
                cake_names.append(name)
            else:
                cake_names.append(f"{name} Edition {len(cake_names)}")

        for i, name in enumerate(cake_names):
            # Varied prices: small/medium/large/premium
            prices = [350, 450, 500, 550, 600, 650, 700, 750, 800, 850,
                      900, 950, 1000, 1100, 1200, 300, 350, 400, 450, 500,
                      550, 600, 650, 700, 750, 800, 900, 1000, 1200, 1500,
                      350, 400, 450, 500, 550, 600, 650, 700, 750, 800,
                      850, 900, 950, 1000, 1100, 1200, 1300, 1400, 1500, 400,
                      450, 500, 550, 600, 650, 700, 750, 800, 850, 900,
                      950, 1000, 1100, 1200, 1300, 1400, 1500, 600, 700, 800,
                      850, 900, 950, 1000, 1100, 1200, 300, 350, 400, 450,
                      500, 550, 600, 650, 700, 750, 800, 850, 900, 950,
                      1000, 1100, 1200, 1300, 1400, 1500, 600, 700, 800, 900]
            price = prices[i % len(prices)]
            products.append(Product(
                product_name=name,
                category="Cake",
                price=float(price),
                description=f"Premium {name.lower()} baked with love. Fresh ingredients, stunning design.",
                image_url="https://images.unsplash.com/photo-1578985545062-69928b1d9587?q=80&w=800&auto=format&fit=crop",
                stock_quantity=30
            ))

        # CATEGORY 3: BENTO CAKES (50 PRODUCTS)
        bento_basics = [
            "Mini Chocolate Bento", "Mini Vanilla Bento", "Mini Red Velvet Bento", "Mini Butterscotch Bento", "Mini Strawberry Bento",
            "Birthday Bento Cake", "Anniversary Bento Cake", "Love Theme Bento Cake", "Thank You Bento Cake", "Best Friend Bento Cake",
            "Cartoon Bento Cake", "Heart Shape Bento Cake", "Pastel Bento Cake", "Floral Bento Cake", "Minimalist Bento Cake"
        ]
        
        bento_names = list(bento_basics)
        themes = ["Cute", "Aesthetic", "Modern", "Classic", "Sweet", "Dreamy", "Luxury", "Happy", "Galaxy", "Rainbow"]
        flavors = ["Chocolate", "Vanilla", "Berry", "Coffee", "Mango", "Caramel"]
        
        while len(bento_names) < 50:
            flavor = flavors[len(bento_names) % len(flavors)]
            theme = themes[len(bento_names) % len(themes)]
            name = f"{theme} {flavor} Bento Cake"
            if name not in bento_names:
                bento_names.append(name)
            else:
                bento_names.append(f"{name} V{len(bento_names)}")

        for i, name in enumerate(bento_names):
            # Varied bento prices
            prices = [200, 250, 280, 300, 320, 350, 380, 400, 450, 500,
                      550, 600, 650, 700, 750, 200, 250, 300, 350, 400,
                      450, 500, 550, 600, 650, 700, 750, 800, 250, 300,
                      350, 400, 450, 500, 550, 600, 200, 250, 300, 350,
                      400, 450, 500, 550, 600, 650, 700, 750, 800, 280]
            price = prices[i % len(prices)]
            products.append(Product(
                product_name=name,
                category="Bento",
                price=float(price),
                description="Small 4-inch aesthetic bento cake. Perfect for gifting and small celebrations.",
                image_url="https://images.unsplash.com/photo-1621236378699-8597ffc34082?q=80&w=800&auto=format&fit=crop",
                stock_quantity=40
            ))

        # CATEGORY 4: CUSTOM CAKES (20 PRODUCTS)
        custom_names = [
            "Photo Print Cake", "Name Printed Cake", "Number Cake", "Alphabet Cake", "Theme Cake",
            "Wedding Cake", "Engagement Cake", "Baby Shower Cake", "Gender Reveal Cake", "Kids Cartoon Cake",
            "Superhero Cake", "Princess Cake", "3-Tier Wedding Cake", "Corporate Logo Cake", "Designer Fondant Cake",
            "Luxury Gold Cake", "Floral Designer Cake", "Custom Message Cake", "Theme Party Cake", "Grand Celebration Cake"
        ]
        
        custom_prices = [800, 1000, 700, 750, 900, 2500, 1500, 1200, 1800, 1000,
                         1200, 1500, 3500, 2000, 2500, 3000, 2200, 600, 1500, 3000]
        for i, name in enumerate(custom_names):
            products.append(Product(
                product_name=name,
                category="Custom",
                price=float(custom_prices[i]),
                description=f"Fully customizable {name.lower()}. Contact us to personalize your dream cake.",
                image_url="https://images.unsplash.com/photo-1542826438-bd32f43d626f?q=80&w=800&auto=format&fit=crop",
                stock_quantity=10
            ))

        db.session.bulk_save_objects(products)
        db.session.commit()
        print(f"Successfully seeded {len(products)} products into the database.")

if __name__ == "__main__":
    seed_database()
