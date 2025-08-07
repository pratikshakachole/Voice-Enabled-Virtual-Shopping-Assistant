import React from 'react';

const Cart = ({ cartItems }) => {
  const totalItems = cartItems ? cartItems.length : 0;
  const totalPrice = cartItems ? cartItems.reduce((sum, item) => sum + item.price, 0) : 0;

  return (
    <div className="cart-container">
      <h2>Shopping Cart ({totalItems} items)</h2>
      
      {totalItems === 0 ? (
        <div className="empty-cart">
          <p>Your cart is empty. Try adding some products!</p>
        </div>
      ) : (
        <>
          <div className="cart-items">
            {cartItems.map((item, index) => (
              <div key={`${item.id}-${index}`} className="cart-item">
                <div className="item-info">
                  <h4 className="item-name">{item.name}</h4>
                  <p className="item-category">{item.category}</p>
                  <p className="item-price">${item.price}</p>
                </div>
              </div>
            ))}
          </div>
          
          <div className="cart-summary">
            <div className="total">
              <strong>Total: ${totalPrice.toFixed(2)}</strong>
            </div>
          </div>
        </>
      )}
    </div>
  );
};

export default Cart; 