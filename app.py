from datetime import UTC, datetime

from flask import Flask, render_template, request

from converter import coins
from inputs import coin_input
from price_cache import CACHE_TIME, get_cached_silver_price

# Run "python app.py" in your terminal to start the application.

# Initialize the Flask application
app = Flask(__name__, template_folder="Templates")


# Handle the homepage and coin conversion
@app.route("/", methods=["GET", "POST"])
def index_page():
    results = error = input_amount = input_denomination = silver_weight = valuation = (
        None
    )

    # Sprint 5: Get cached silver price and timestamp
    silver_price, last_updated = get_cached_silver_price()
    price_error = "Could not fetch the silver price" if silver_price is None else None

    price_is_stale = (
        last_updated is not None and datetime.now(UTC) - last_updated >= CACHE_TIME
    )

    if request.method == "POST":
        results, error, input_amount, input_denomination, silver_weight, valuation = (
            coin_input(request.form, silver_price)
        )

    return render_template(
        "index.html",
        coins=coins,
        results=results,
        error=error,
        input_amount=input_amount,
        input_denomination=input_denomination,
        silver_weight=silver_weight,
        valuation=valuation,
        silver_price=silver_price,
        last_updated=last_updated,
        price_error=price_error,
        price_is_stale=price_is_stale,
    )


# Starts the Flask server.
if __name__ == "__main__":
    app.run(debug=True)
