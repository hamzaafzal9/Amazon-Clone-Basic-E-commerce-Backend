// ==========================================
// 1. GLOBAL LOGIC (Runs immediately)
// ==========================================

function logout() {
    localStorage.removeItem("token");
    localStorage.removeItem("user_email");
    localStorage.removeItem("user_role"); // Clear role
    window.location.href = "/";
}

// Toggle Navbar based on login state
const token = localStorage.getItem("token");
const userEmail = localStorage.getItem("user_email");
const userRole = localStorage.getItem("user_role"); // Get Role

if (token) {
    // Hide Login/Register
    if (document.getElementById("nav-login")) document.getElementById("nav-login").style.display = "none";
    if (document.getElementById("nav-register")) document.getElementById("nav-register").style.display = "none";

    // Show Common Logged In Items
    if (document.getElementById("nav-logout")) document.getElementById("nav-logout").style.display = "block";
    if (document.getElementById("nav-profile")) document.getElementById("nav-profile").style.display = "block";

    // Show User Email
    if (document.getElementById("nav-user-display")) {
        document.getElementById("nav-user-display").style.display = "block";
        document.getElementById("user-email-text").innerText = `Hello, ${userEmail || "User"}`;
    }

    // RBAC: Only show Seller Tools if role is 'seller'
    if (userRole === "seller") {
        if (document.getElementById("nav-create-product")) document.getElementById("nav-create-product").style.display = "block";
        if (document.getElementById("nav-seller-dash")) document.getElementById("nav-seller-dash").style.display = "block";
    }
}

// ==========================================
// 2. SHOPPING CART FUNCTIONS
// ==========================================

function addToCart(id, name, price, image) {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    let existingItem = cart.find(item => item.id === id);

    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({ id, name, price, image, quantity: 1 });
    }

    localStorage.setItem("cart", JSON.stringify(cart));
    alert(`${name} added to cart!`);
}

function loadCartPage() {
    const cartItemsContainer = document.getElementById("cart-items");
    const totalElement = document.getElementById("cart-total");
    const emptyMsg = document.getElementById("empty-cart-msg");

    if (!cartItemsContainer) return;

    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    let total = 0;

    cartItemsContainer.innerHTML = "";

    if (cart.length === 0) {
        emptyMsg.style.display = "block";
        totalElement.innerText = "$0.00";
        return;
    }

    cart.forEach((item, index) => {
        const itemTotal = (item.price * item.quantity) / 100;
        total += itemTotal;

        cartItemsContainer.innerHTML += `
            <tr>
                <td>
                    <div class="d-flex align-items-center">
                        <img src="${item.image}" width="50" class="me-2">
                        <span>${item.name}</span>
                    </div>
                </td>
                <td>$${(item.price / 100).toFixed(2)}</td>
                <td>${item.quantity}</td>
                <td>
                    <button class="btn btn-sm btn-danger" onclick="removeFromCart(${index})">Remove</button>
                </td>
            </tr>
        `;
    });

    totalElement.innerText = `$${total.toFixed(2)}`;
}

function removeFromCart(index) {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    cart.splice(index, 1);
    localStorage.setItem("cart", JSON.stringify(cart));
    loadCartPage();
}

async function checkout() {
    const token = localStorage.getItem("token");
    const msg = document.getElementById("checkout-msg");

    if (!token) {
        alert("Please login to place an order.");
        window.location.href = "/login";
        return;
    }

    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    if (cart.length === 0) {
        alert("Cart is empty!");
        return;
    }

    const orderItems = cart.map(item => ({
        product_id: parseInt(item.id),
        quantity: item.quantity
    }));

    try {
        const response = await fetch("/orders/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify({ items: orderItems })
        });

        if (response.ok) {
            localStorage.removeItem("cart");
            loadCartPage();
            msg.innerHTML = `<div class="alert alert-success">Order Placed Successfully!</div>`;
        } else {
            const data = await response.json();
            msg.innerHTML = `<div class="alert alert-danger">Error: ${data.detail}</div>`;
        }
    } catch (error) {
        console.error(error);
        msg.innerHTML = `<div class="alert alert-danger">Connection Failed</div>`;
    }
}


// ==========================================
// 3. PAGE EVENT LISTENERS
// ==========================================
document.addEventListener("DOMContentLoaded", () => {

    loadCartPage();

    // REGISTRATION FORM
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const email = document.getElementById("email").value;
            const password = document.getElementById("password").value;
            const isSeller = document.getElementById("isSeller").checked; // Check box status
            const messageDiv = document.getElementById("message");

            // Determine Role
            const role = isSeller ? "seller" : "customer";

            try {
                const response = await fetch("/users/", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        email: email,
                        password: password,
                        role: role // Send selected role
                    })
                });
                const data = await response.json();
                if (response.ok) {
                    messageDiv.innerHTML = `<div class="alert alert-success">Account created! Redirecting...</div>`;
                    setTimeout(() => { window.location.href = "/login"; }, 2000);
                } else {
                    messageDiv.innerHTML = `<div class="alert alert-danger">Error: ${data.detail}</div>`;
                }
            } catch (error) { console.error(error); }
        });
    }

    // LOGIN FORM (Updated to save Role)
    const loginForm = document.getElementById("loginForm");
    if (loginForm) {
        loginForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const email = document.getElementById("email").value;
            const password = document.getElementById("password").value;
            const messageDiv = document.getElementById("message");
            const formData = new URLSearchParams();
            formData.append("username", email);
            formData.append("password", password);

            try {
                const response = await fetch("/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: formData
                });
                const data = await response.json();
                if (response.ok) {
                    // SAVE ALL USER DATA
                    localStorage.setItem("token", data.access_token);
                    localStorage.setItem("user_email", data.email);
                    localStorage.setItem("user_role", data.role);

                    messageDiv.innerHTML = `<div class="alert alert-success">Login successful! Redirecting...</div>`;
                    setTimeout(() => { window.location.href = "/"; }, 1000);
                } else {
                    messageDiv.innerHTML = `<div class="alert alert-danger">Login failed: ${data.detail}</div>`;
                }
            } catch (error) { console.error(error); }
        });
    }

    // PRODUCT FORM
    const productForm = document.getElementById("productForm");
    if (productForm) {
        productForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const token = localStorage.getItem("token");
            const msg = document.getElementById("msg");
            if (!token) { window.location.href = "/login"; return; }

            const productData = {
                name: document.getElementById("name").value,
                description: document.getElementById("description").value,
                price: document.getElementById("price").value,
                stock_quantity: document.getElementById("stock").value,
                category: document.getElementById("category").value,
                image_url: document.getElementById("image_url").value
            };

            try {
                const response = await fetch("/products/", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "Authorization": `Bearer ${token}`
                    },
                    body: JSON.stringify(productData)
                });
                if (response.ok) {
                    msg.innerHTML = `<div class="alert alert-success">Product Published! Redirecting...</div>`;
                    setTimeout(() => window.location.href = "/", 1500);
                } else {
                    const data = await response.json();
                    msg.innerHTML = `<div class="alert alert-danger">Error: ${data.detail}</div>`;
                }
            } catch (error) { console.error(error); }
        });
    }
});