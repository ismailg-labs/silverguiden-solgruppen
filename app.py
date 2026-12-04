from flask import Flask, request, render_template

from converter import coins, convert

# Run "python app.py" in your terminal to start the application.

# Initialize the Flask application
app = Flask(__name__, template_folder="Templates")

# Handle the homepage and coin conversion
@app.route("/", methods=["GET", "POST"])
def index_page():
    results = []

    if request.method == "POST":
        # Get the user input
        amount = int(request.form["amount"])
        from_coin = request.form["from_coin"]

        # Convert the selected coin into all coin types
        for coin in coins:
            result = convert(amount, from_coin, coin)
            results.append((coin, result))

    # Return the coins and convertion results
    return render_template("index.html", coins=coins, results=results)


# Starts the Flask server.
if __name__ == "__main__":
    app.run(debug=True)