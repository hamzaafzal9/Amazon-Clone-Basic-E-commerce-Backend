# 🛒 Amazon Clone - Multi-Vendor E-Commerce Platform

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68%2B-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)
![Status](https://img.shields.io/badge/Status-Deployed-success)

## 📌 Project Overview
This project is a fully functional, full-stack **E-Commerce Application** designed to simulate a real-world multi-vendor marketplace. Built with a **FastAPI** backend and a **Jinja2/Bootstrap** frontend, it provides a seamless shopping experience for customers and a comprehensive management dashboard for vendors.

The project was architected to meet specific academic requirements for a modern **Multi-Vendor Marketplace**, emphasizing security, role-based access control, and dynamic content management.

---

## 🚀 Live Demo
The application is currently deployed and live on **Render**.
**🔗 Live Link:** [https://amazon-clone-basic-e-commerce-backend.onrender.com/](https://amazon-clone-basic-e-commerce-backend.onrender.com)
*(Note: If the site is sleeping, please allow 30-50 seconds for the server to wake up.)*

---

## ✅ Assignment Requirements & Implementation Status

Below is a detailed breakdown of the core requirements for this assignment and how each was successfully engineered into the final product.

### 1. 🔐 User Authentication & Role-Based Access Control (RBAC)
* **Requirement:** The system must support secure registration and login functionalities. Crucially, it must distinguish between "Customers" (Buyers) and "Vendors" (Sellers).
* **✅ Implementation:**
    * **Secure Auth:** Implemented industry-standard **JWT (JSON Web Token)** authentication to secure all endpoints.
    * **Dual Roles:** The registration flow allows users to self-select as a "Vendor."
    * **Permission Guards:**
        * **Customers:** Access to Storefront, Cart, and Order History.
        * **Sellers:** Exclusive access to the *Seller Dashboard* and *Product Creation* tools.

### 2. 📦 Product Management & Inventory
* **Requirement:** Vendors must be able to publish products with details such as pricing, descriptions, and stock levels.
* **✅ Implementation:**
    * **Dynamic Creation:** Built a "Sell Product" interface allowing real-time product listing.
    * **Stock Logic:** Automated inventory management where stock quantity automatically decrements upon successful checkout.
    * **Rich Media:** Supports external image URLs to render high-quality product visuals.

### 3. 🔍 Search, Filtering & Discovery
* **Requirement:** Users should be able to navigate the catalog efficiently using search keywords and category filters.
* **✅ Implementation:**
    * **Global Search:** Integrated a backend-powered search bar in the navigation header that filters results by product name.
    * **Smart Sidebar:** Developed a category sidebar allowing users to filter products by specific genres (e.g., *Electronics, Outdoors, Books*).

### 4. 🛒 Shopping Cart & Seamless Checkout
* **Requirement:** A persistent shopping experience where users can collect items and purchase them in a single transaction.
* **✅ Implementation:**
    * **Persistent Cart:** Engineered a JavaScript-based shopping cart using **LocalStorage**, ensuring users don't lose items even if they refresh the page.
    * **Order Conversion:** Created a robust checkout flow that converts temporary cart items into permanent database Order records.

### 5. 🚚 Order Management & Fulfillment
* **Requirement:** A complete order lifecycle system where Users can track purchases and Sellers can fulfill them.
* **✅ Implementation:**
    * **User History:** A "My Orders" page displaying purchase dates, total costs, and current status.
    * **Seller Dashboard:** A specialized interface for Vendors to view incoming orders and update statuses (e.g., from *Pending* → *Shipped* → *Delivered*).

### 6. ⭐ Social Proof (Reviews & Ratings)
* **Requirement:** A system for users to provide feedback on products they have interacted with.
* **✅ Implementation:**
    * **Rating System:** Implemented a 1-5 star rating logic.
    * **User Feedback:** Integrated a comment section on Product Detail pages to display community reviews.

---

## 🛠️ Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | Python & FastAPI | High-performance, async API framework. |
| **Database** | SQLite / PostgreSQL | Robust data storage for Users, Products, and Orders. |
| **Frontend** | HTML5, Jinja2, Bootstrap 5 | Responsive, server-side rendered UI. |
| **Scripting** | JavaScript (ES6) | Handles Cart logic and async API calls. |
| **Deployment** | Render Cloud | Hosting platform for the web service. |

---

## 📂 Project Structure
```text
📦 amazon_clone
 ┣ 📂 app
 ┃ ┣ 📂 core          # Database & Security configs
 ┃ ┣ 📂 models        # SQLAlchemy Database Models (User, Product, Order)
 ┃ ┣ 📂 routers       # API Endpoints (Auth, Web, API)
 ┃ ┣ 📂 schemas       # Pydantic Data Validation
 ┃ ┣ 📂 static        # CSS, Images, and JavaScript
 ┃ ┣ 📂 templates     # Jinja2 HTML Files
 ┃ ┗ 📜 main.py       # Application Entry Point
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
