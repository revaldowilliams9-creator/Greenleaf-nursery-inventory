from flask import Flask, request, redirect, url_for
from markupsafe import escape
import sqlite3

app = Flask(__name__)
DB_NAME = "nursery.db"


def initialize_database():
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS plants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)
        # Seed the table with sample plants if it is empty
        cursor.execute("SELECT COUNT(*) FROM plants")
        if cursor.fetchone()[0] == 0:
            sample_plants = [("Fern", 45.00), ("Aloe Vera", 30.00), ("Basil", 15.00)]
            cursor.executemany("INSERT INTO plants (name, price) VALUES (?, ?)", sample_plants)
        connection.commit()


# Initialise database when app starts
initialize_database()


@app.route("/")
def home():
    return """
    <html>
        <head><title>GreenLeaf Nursery</title></head>
        <body>
            <h2>🌿 GreenLeaf Nursery Inventory Manager</h2>
            <p>
                <a href="/plants">View Plant Inventory</a> | 
                <a href="/add">Add New Plant</a> | 
                <a href="/update">Update a Plant Price</a>
            </p>
        </body>
    </html>
    """


@app.route("/plants")
def view_plants():
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT id, name, price FROM plants")
        all_plants = cursor.fetchall()

    html_output = """
    <html>
        <head>
            <title>Plant Inventory</title>
        </head>
        <body>
            <h2>GreenLeaf Nursery - Current Price List</h2>
            <table border="1" cellpadding="8" cellspacing="0">
                <tr>
                    <th>ID</th>
                    <th>Plant Name</th>
                    <th>Price</th>
                    <th>Actions</th>
                </tr>
    """

    for plant in all_plants:
        plant_id = plant[0]
        plant_name = escape(plant[1])
        plant_price = plant[2]
        html_output += f"""
                <tr>
                    <td>{plant_id}</td>
                    <td>{plant_name}</td>
                    <td>R{plant_price:.2f}</td>
                    <td>
                        <form method="POST" action="/delete/{plant_id}" style="margin:0;">
                            <button type="submit" onclick="return confirm('Delete {plant_name}?');">Delete</button>
                        </form>
                    </td>
                </tr>
        """

    html_output += """
            </table>
            <br>
            <a href="/add">Add New Plant</a> | 
            <a href="/update">Update a Plant Price</a> | 
            <a href="/">Home</a>
        </body>
    </html>
    """
    return html_output


@app.route("/add", methods=["GET", "POST"])
def add_plant():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        price = request.form.get("price")

        # Validation block
        if not name or not price:
            return "<h3>Error: Both Plant Name and Price are required fields.</h3><a href='/add'>Try Again</a>"

        try:
            price = float(price)
            if price < 0:
                return "<h3>Error: Price cannot be negative.</h3><a href='/add'>Try Again</a>"
        except ValueError:
            return "<h3>Error: Invalid numerical price provided.</h3><a href='/add'>Try Again</a>"

        # Insert new plant into database
        with sqlite3.connect(DB_NAME) as connection:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO plants (name, price) VALUES (?, ?)", (name, price))
            connection.commit()

        return f"<h3>Success: '{escape(name)}' added at R{price:.2f}!</h3><br><a href='/plants'>View Updated Plant List</a>"

    # GET Request: Return HTML form to add a new plant
    return """
    <html>
        <head><title>Add New Plant</title></head>
        <body>
            <h2>GreenLeaf Nursery - Add New Plant</h2>
            <form method="POST" action="/add">
                <label for="name">Plant Name:</label><br>
                <input type="text" id="name" name="name" required><br><br>
                
                <label for="price">Retail Price (R):</label><br>
                <input type="number" step="0.01" id="price" name="price" required><br><br>
                
                <input type="submit" value="Add Plant">
            </form>
            <br>
            <a href="/plants">View Current Price List</a> | <a href="/">Home</a>
        </body>
    </html>
    """


@app.route("/update", methods=["GET", "POST"])
def update_price():
    if request.method == "POST":
        plant_id = request.form.get("plant_id")
        new_price = request.form.get("new_price")

        # Validation block
        if not plant_id or not new_price:
            return "<h3>Error: Both Plant ID and New Price are required fields.</h3><a href='/update'>Try Again</a>"

        try:
            plant_id = int(plant_id)
            new_price = float(new_price)
            if new_price < 0:
                return "<h3>Error: Price cannot be negative.</h3><a href='/update'>Try Again</a>"
        except ValueError:
            return "<h3>Error: Invalid numerical values provided.</h3><a href='/update'>Try Again</a>"

        with sqlite3.connect(DB_NAME) as connection:
            cursor = connection.cursor()

            # Verify if the plant exists
            cursor.execute("SELECT * FROM plants WHERE id = ?", (plant_id,))
            if cursor.fetchone() is None:
                return f"<h3>Error: Plant with ID {plant_id} does not exist.</h3><a href='/update'>Try Again</a>"

            # Execute UPDATE statement
            cursor.execute("UPDATE plants SET price = ? WHERE id = ?", (new_price, plant_id))
            connection.commit()

        return f"<h3>Success: Price for Plant ID {plant_id} updated to R{new_price:.2f}!</h3><br><a href='/plants'>View Updated Plant List</a>"

    # GET Request: Return the HTML form to update plant prices
    return """
    <html>
        <head><title>Update Plant Price</title></head>
        <body>
            <h2>GreenLeaf Nursery - Update Plant Price</h2>
            <form method="POST" action="/update">
                <label for="plant_id">Plant ID:</label><br>
                <input type="number" id="plant_id" name="plant_id" required><br><br>
                
                <label for="new_price">New Price (R):</label><br>
                <input type="number" step="0.01" id="new_price" name="new_price" required><br><br>
                
                <input type="submit" value="Update Price">
            </form>
            <br>
            <a href="/plants">View Current Price List</a> | <a href="/">Home</a>
        </body>
    </html>
    """


@app.route("/delete/<int:plant_id>", methods=["POST"])
def delete_plant(plant_id):
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM plants WHERE id = ?", (plant_id,))
        connection.commit()

    return redirect(url_for("view_plants"))


if __name__ == "__main__":
    app.run(debug=True)
