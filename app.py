from flask import Flask, render_template,request
from converter import coins
from inputs import coin_input

# Run "python app.py" in your terminal to start the application.

# Initialize the Flask application
app = Flask(__name__, template_folder="Templates")

# Define the homepage route and render the HTML template
@app.route("/")
def index_page():
    results = None
    error = None
    input_amount = None
    input_denomination = None

    if request.method == "POST":
        results, error, input_amount, input_denomination = handle_coin_input(request.form)

    return render_template(
        "index.html",
        denominations=coins.keys(),
        results=results,
        error=error,
        input_amount=input_amount,
        input_denomination=input_denomination
    )



# Starts the Flask server.
if __name__ == "__main__":
    app.run(debug=True)