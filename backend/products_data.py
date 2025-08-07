# Sample product data
products = [
    {"id": 1, "name": "iPhone 15", "price": 999.99, "category": "electronics"},
    {"id": 2, "name": "Samsung Galaxy S24", "price": 899.99, "category": "electronics"},
    {"id": 3, "name": "MacBook Pro", "price": 1999.99, "category": "electronics"},
    {"id": 4, "name": "Dell XPS 13", "price": 1299.99, "category": "electronics"},
    {"id": 5, "name": "Nike Air Max", "price": 129.99, "category": "shoes"},
    {"id": 6, "name": "Adidas Ultraboost", "price": 179.99, "category": "shoes"},
    {"id": 7, "name": "Levi's Jeans", "price": 79.99, "category": "clothing"},
    {"id": 8, "name": "H&M T-Shirt", "price": 19.99, "category": "clothing"},
    {"id": 9, "name": "Sony WH-1000XM4", "price": 349.99, "category": "electronics"},
    {"id": 10, "name": "Apple Watch", "price": 399.99, "category": "electronics"}
]

# Shopping cart (in-memory storage)
cart = []

def search_products(keyword):
    """Search for products by keyword"""
    if not keyword:
        return products
    
    keyword = keyword.lower()
    matching_products = []
    
    for product in products:
        if (keyword in product['name'].lower() or 
            keyword in product['category'].lower()):
            matching_products.append(product)
    
    return matching_products

def add_to_cart(product_name):
    """Add a product to the cart"""
    product_name = product_name.lower()
    
    # Find the product
    product = None
    for p in products:
        if product_name in p['name'].lower():
            product = p
            break
    
    if product:
        cart.append(product)
        return {"success": True, "message": f"Added {product['name']} to cart"}
    else:
        return {"success": False, "message": f"Product '{product_name}' not found"}

def get_cart():
    """Get current cart items"""
    return cart.copy()

def clear_cart():
    """Clear the cart"""
    global cart
    cart = []
    return {"success": True, "message": "Cart cleared"}

def remove_from_cart(product_name):
    """Remove a product from the cart"""
    product_name = product_name.lower()
    
    for i, item in enumerate(cart):
        if product_name in item['name'].lower():
            removed_item = cart.pop(i)
            return {"success": True, "message": f"Removed {removed_item['name']} from cart"}
    
    return {"success": False, "message": f"Product '{product_name}' not found in cart"} 