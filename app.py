from flask import Flask, request, render_template

from converter import coins, convert
from inputs import coin_input

# Run "python app.py" in your terminal to start the application.

# Initialize the Flask application
app = Flask(__name__, template_folder="Templates")

# Handle the homepage and coin conversion
@app.route("/", methods=["GET", "POST"])
def index_page():
    results = error = input_amount = input_denomination = silver_weight = valuation = None
    if request.method == "POST":
        results, error, input_amount, input_denomination, silver_weight, valuation = coin_input(request.form)

    return render_template(
        "index.html",
        coins=coins,
        results= results,
        error=error,
        input_amount= input_amount,
        input_denomination=input_denomination,
        silver_weight=silver_weight,
        valuation=valuation
    )



# Starts the Flask server.
if __name__ == "__main__":
    app.run(debug=True)