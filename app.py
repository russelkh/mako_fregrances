from flask import Flask, render_template, jsonify, request, session
import json
import os

app = Flask(__name__)
app.secret_key = 'mako_fragrance_secret_key_2025'

# Sample product data
PRODUCTS = [
    {
        'id': 1,
        'name': 'Mako Noir',
        'price': 189,
        'image': 'https://images.pexels.com/photos/965989/pexels-photo-965989.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'A sophisticated blend of bergamot, cedar, and vanilla',
        'category': 'Unisex',
        'size': '100ml',
        'featured': True
    },
    {
        'id': 2,
        'name': 'Mako Forest',
        'price': 165,
        'image': 'https://images.pexels.com/photos/1190829/pexels-photo-1190829.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'Fresh pine and eucalyptus with hints of amber',
        'category': 'Men',
        'size': '75ml',
        'featured': True
    },
    {
        'id': 3,
        'name': 'Mako Rose',
        'price': 210,
        'image': 'https://images.pexels.com/photos/1070850/pexels-photo-1070850.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'Elegant rose petals with white musk and sandalwood',
        'category': 'Women',
        'size': '100ml',
        'featured': True
    },
    {
        'id': 4,
        'name': 'Mako Ocean',
        'price': 155,
        'image': 'https://images.pexels.com/photos/1191531/pexels-photo-1191531.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'Fresh marine notes with citrus and sea salt',
        'category': 'Unisex',
        'size': '75ml',
        'featured': False
    },
    {
        'id': 5,
        'name': 'Mako Gold',
        'price': 245,
        'image': 'https://images.pexels.com/photos/1389994/pexels-photo-1389994.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'Luxurious oud with saffron and golden amber',
        'category': 'Unisex',
        'size': '100ml',
        'featured': False
    },
    {
        'id': 6,
        'name': 'Mako Spring',
        'price': 175,
        'image': 'https://images.pexels.com/photos/1337477/pexels-photo-1337477.jpeg?auto=compress&cs=tinysrgb&w=800',
        'description': 'Light florals with green tea and white cedar',
        'category': 'Women',
        'size': '75ml',
        'featured': False
    }
]

@app.route('/')
def home():
    featured_products = [p for p in PRODUCTS if p.get('featured', False)]
    return render_template('index.html', products=featured_products)

@app.route('/shop')
def shop():
    category = request.args.get('category', 'all')
    if category == 'all':
        products = PRODUCTS
    else:
        products = [p for p in PRODUCTS if p['category'].lower() == category.lower()]
    return render_template('shop.html', products=products, selected_category=category)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404
    return render_template('product.html', product=product)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/api/cart', methods=['GET', 'POST'])
def cart():
    if 'cart' not in session:
        session['cart'] = []
    
    if request.method == 'POST':
        data = request.get_json()
        product_id = data.get('product_id')
        action = data.get('action', 'add')
        
        if action == 'add':
            # Check if product exists in cart
            existing_item = next((item for item in session['cart'] if item['id'] == product_id), None)
            if existing_item:
                existing_item['quantity'] += 1
            else:
                product = next((p for p in PRODUCTS if p['id'] == product_id), None)
                if product:
                    session['cart'].append({
                        'id': product_id,
                        'name': product['name'],
                        'price': product['price'],
                        'image': product['image'],
                        'quantity': 1
                    })
        elif action == 'remove':
            session['cart'] = [item for item in session['cart'] if item['id'] != product_id]
        elif action == 'update':
            quantity = data.get('quantity', 1)
            for item in session['cart']:
                if item['id'] == product_id:
                    item['quantity'] = quantity
                    break
        
        session.modified = True
    
    return jsonify(session['cart'])

if __name__ == '__main__':
    app.run(debug=True, port=5000)