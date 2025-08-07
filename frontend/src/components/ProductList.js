import React from 'react';

const ProductList = ({ products }) => {
  if (!products || products.length === 0) {
    return (
      <div className="product-list">
        <div className="no-products">
          <p>No products found. Try searching for something!</p>
        </div>
      </div>
    );
  }

  return (
    <div className="product-list">
      <h2>Products ({products.length})</h2>
      <div className="product-grid">
        {products.map((product) => (
          <div key={product.id} className="product-card">
            <div className="product-info">
              <h3 className="product-name">{product.name}</h3>
              <p className="product-category">{product.category}</p>
              <p className="product-price">${product.price}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ProductList; 