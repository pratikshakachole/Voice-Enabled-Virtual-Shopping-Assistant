import re

def parse_command(command):
    """
    Parse a voice command and return intent and product name
    Returns: dict with 'intent' and 'product_name' keys
    """
    command = command.lower().strip()
    
    # Search patterns
    search_patterns = [
        r'search\s+(?:for\s+)?(.+)',
        r'find\s+(.+)',
        r'look\s+for\s+(.+)',
        r'(.+)\s+(?:products?|items?)'
    ]
    
    # Add to cart patterns
    add_patterns = [
        r'add\s+(.+?)\s+(?:to\s+)?cart',
        r'put\s+(.+?)\s+(?:in\s+)?cart',
        r'buy\s+(.+)',
        r'purchase\s+(.+)'
    ]
    
    # Show cart patterns
    cart_patterns = [
        r'show\s+(?:my\s+)?cart',
        r'display\s+(?:my\s+)?cart',
        r'what\s+(?:is\s+)?(?:in\s+)?(?:my\s+)?cart',
        r'cart\s+items?',
        r'view\s+(?:my\s+)?cart'
    ]
    
    # Check for search intent
    for pattern in search_patterns:
        match = re.search(pattern, command)
        if match:
            product_name = match.group(1).strip()
            return {
                'intent': 'search',
                'product_name': product_name
            }
    
    # Check for add to cart intent
    for pattern in add_patterns:
        match = re.search(pattern, command)
        if match:
            product_name = match.group(1).strip()
            return {
                'intent': 'add_to_cart',
                'product_name': product_name
            }
    
    # Check for show cart intent
    for pattern in cart_patterns:
        if re.search(pattern, command):
            return {
                'intent': 'show_cart',
                'product_name': None
            }
    
    # Default: unknown intent
    return {
        'intent': 'unknown',
        'product_name': None
    } 