import React, { useState } from 'react';
import VoiceCommandButton from './components/VoiceCommandButton';
import ProductList from './components/ProductList';
import Cart from './components/Cart';
import './styles/app.css';

function App() {
  const [products, setProducts] = useState([]);
  const [cartItems, setCartItems] = useState([]);
  const [message, setMessage] = useState('');

  const handleCommandProcessed = (result) => {
    setMessage(result.message || '');
    
    switch (result.action) {
      case 'search':
        setProducts(result.products || []);
        break;
      case 'add_to_cart':
        setCartItems(result.cart || []);
        break;
      case 'show_cart':
        setCartItems(result.cart || []);
        break;
      default:
        // Handle unknown actions
        break;
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>🎤 Voice Shopping Assistant</h1>
        <p>Use your voice to search products and manage your cart!</p>
      </header>

      <main className="app-main">
        <div className="voice-section">
          <VoiceCommandButton onCommandProcessed={handleCommandProcessed} />
          {message && (
            <div className="message">
              {message}
            </div>
          )}
        </div>

        <div className="content-section">
          <div className="products-section">
            <ProductList products={products} />
          </div>
          
          <div className="cart-section">
            <Cart cartItems={cartItems} />
          </div>
        </div>
      </main>

      <footer className="app-footer">
        <p>Try saying: "Search for iPhone", "Add MacBook to cart", or "Show cart"</p>
      </footer>
    </div>
  );
}

export default App; 