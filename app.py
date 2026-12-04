from flask import Flask, render_template

# Run "python app.py" in your terminal to start the application.

# Initialize the Flask application
app = Flask(__name__, template_folder="Templates")

# Define the homepage route and render the HTML template
@app.route("/")
def index_page():
    return render_template("index.html")


# Starts the Flask server.
if __name__ == "__main__":
    app.run(debug=True)