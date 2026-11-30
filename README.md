# 🌿 GreenLeaf Nursery Inventory Manager

A lightweight full-stack web application built with **Python**, **Flask**, and **SQLite** that allows nursery staff to manage plant inventory—adding new stock, viewing live pricing, updating retail prices, and removing discontinued plants through a browser interface.

## 💡 Why I Built This
I built this web application to practice connecting a Python backend to a relational SQLite database with full **CRUD (Create, Read, Update, Delete)** functionality. My goal was to replace static spreadsheets with a clean browser interface that enforces strict server-side input validation against empty fields, negative prices, or invalid product IDs.

## 📸 Live Preview
<img width="300" height="200" alt="image" src="https://github.com/user-attachments/assets/5796bf75-d50b-44ef-a45b-f3d5b02983f6" />

## ✨ Key Features
* 🌱 **Automated Database Seeding:** Initializes a local SQLite database (`nursery.db`) and populates starter inventory on launch.
* ➕ **Add New Inventory (`/add`):** Allows staff to insert new plants into the catalog with server-side validation for names and non-negative ZAR (`R`) pricing.
* 📋 **Live Inventory View (`/plants`):** Queries the database and renders a clean HTML table of plant IDs, names, prices, and inline delete actions.
* 🛡️ **Validated Price Updates (`/update`):** Supports both `GET` and `POST` requests with validation to reject missing fields, negative prices, or non-existent plant IDs.
* 🗑️ **Delete Discontinued Stock (`/delete/<id>`):** Handles `POST` deletion requests with browser confirmation prompts to safely remove items from the catalog.

## 🛣️ Application Routes

| Route | Methods | CRUD Action | Description |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | — | Welcome page with navigation links across all inventory features |
| `/add` | `GET`, `POST` | **Create** | Form and backend handler to validate and add new plants |
| `/plants` | `GET` | **Read** | Displays the live plant catalog, current ZAR pricing, and delete buttons |
| `/update` | `GET`, `POST` | **Update** | Form and backend handler for validating and updating plant prices |
| `/delete/<id>` | `POST` | **Delete** | Removes a specific plant entry by ID and redirects back to `/plants` |

## 🛠️ Tech Stack
* **Backend:** Python 3, Flask
* **Database:** SQLite3
* **Frontend:** HTML5

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/revaldowilliams9-creator/Greenleaf-nursery-inventory.git
   cd Greenleaf-nursery-inventory
   ```

2. **Install Flask and launch the server:**
   ```bash
   pip install flask
   python app.py
   ```

3. **Open the app in your browser:**
   Navigate to `http://127.0.0.1:5000` to access the nursery dashboard.
