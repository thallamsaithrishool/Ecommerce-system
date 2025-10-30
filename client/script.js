
const API_URL = "http://127.0.0.1:5000";

async function loadProducts() {
  const response = await fetch(`${API_URL}/products`);
  const products = await response.json();
  const container = document.getElementById("product-list");
  container.innerHTML = "";

  products.forEach(p => {
    const div = document.createElement("div");
    div.className = "product";
    div.innerHTML = `
      <h3>${p.name}</h3>
      <p>Price: ₹${p.price}</p>
      <p>Stock: ${p.stock}</p>
      <button onclick="orderProduct('${p.id}')">Order</button>
    `;
    container.appendChild(div);
  });
}

async function orderProduct(productId) {
  const response = await fetch(`${API_URL}/order`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ product_id: productId })
  });
  const result = await response.json();
  alert(result.message || result.error);
  loadProducts();
  loadOrders();
}

async function loadOrders() {
  const response = await fetch(`${API_URL}/orders`);
  const orders = await response.json();
  const container = document.getElementById("order-list");
  container.innerHTML = "";

  orders.forEach(o => {
    const div = document.createElement("div");
    div.className = "order";
    div.innerHTML = `<p>Ordered: ${o.product_id}</p>`;
    container.appendChild(div);
  });
}

loadProducts();
loadOrders();
