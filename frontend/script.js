// CoffeeApp Frontend JavaScript

/**
 * Main initialization function
 * Called when the DOM is fully loaded
 */
document.addEventListener('DOMContentLoaded', function() {
    console.log('CoffeeApp loaded successfully!');
    loadProducts();
});

/**
 * Placeholder function to load products
 * This will be connected to the backend API in future development
 */
function loadProducts() {
    const productList = document.getElementById('product-list');
    
    // Placeholder product data
    const products = [
        { name: 'Ethiopian Yirgacheffe', description: 'Bright and fruity with floral notes' },
        { name: 'Colombian Supremo', description: 'Smooth and balanced with nutty undertones' },
        { name: 'Sumatra Mandheling', description: 'Earthy and full-bodied with low acidity' }
    ];
    
    // Clear loading message
    productList.innerHTML = '';
    
    // Display products
    products.forEach(function(product) {
        const productCard = document.createElement('div');
        productCard.className = 'product-card';
        
        const productName = document.createElement('h3');
        productName.textContent = product.name;
        
        const productDesc = document.createElement('p');
        productDesc.textContent = product.description;
        
        productCard.appendChild(productName);
        productCard.appendChild(productDesc);
        productList.appendChild(productCard);
    });
}

/**
 * Placeholder function for future API calls
 * @param {string} endpoint - API endpoint to call
 * @returns {Promise} - Promise resolving to API response
 */
function fetchFromAPI(endpoint) {
    const baseURL = 'http://localhost:8080/api';
    return fetch(baseURL + endpoint)
        .then(function(response) {
            if (!response.ok) {
                throw new Error('HTTP error! status: ' + response.status);
            }
            return response.json();
        })
        .catch(function(error) {
            console.error('API Error:', error);
        });
}
