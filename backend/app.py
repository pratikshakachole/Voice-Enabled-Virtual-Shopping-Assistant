from flask import Flask, request, jsonify
from flask_cors import CORS
from command_parser import parse_command
from products_data import search_products, add_to_cart, get_cart

app = Flask(__name__)
CORS(app)

@app.route('/process-command', methods=['POST'])
def process_command():
    try:
        data = request.get_json()
        command = data.get('command', '').lower()
        
        if not command:
            return jsonify({"error": "No command provided"}), 400
        
        # Parse the command
        parsed = parse_command(command)
        intent = parsed.get('intent')
        product_name = parsed.get('product_name')
        
        # Process based on intent
        if intent == 'search':
            products = search_products(product_name)
            return jsonify({
                "action": "search",
                "products": products,
                "message": f"Found {len(products)} products matching '{product_name}'"
            })
        
        elif intent == 'add_to_cart':
            result = add_to_cart(product_name)
            if result['success']:
                return jsonify({
                    "action": "add_to_cart",
                    "message": f"Added {product_name} to cart",
                    "cart": get_cart()
                })
            else:
                return jsonify({
                    "action": "add_to_cart",
                    "error": result['message']
                }), 400
        
        elif intent == 'show_cart':
            cart_items = get_cart()
            return jsonify({
                "action": "show_cart",
                "cart": cart_items,
                "message": f"Cart contains {len(cart_items)} items"
            })
        
        else:
            return jsonify({
                "action": "unknown",
                "message": "I didn't understand that command. Try saying 'search for [product]', 'add [product] to cart', or 'show cart'"
            })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 