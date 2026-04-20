from flask import Flask, jsonify, render_template

from config import SECRET_KEY
from routes.ai_tool_routes import ai_bp
from routes.auth_routes import auth_bp
from routes.contact_routes import contact_bp
from routes.resource_routes import resource_bp
from routes.user_routes import user_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(user_bp, url_prefix="/user")
app.register_blueprint(resource_bp, url_prefix="/resources")
app.register_blueprint(ai_bp, url_prefix="/ai-tools")
app.register_blueprint(contact_bp, url_prefix="/contact")


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resources-page")
def resources_page():
    return render_template("resource.html")

@app.route("/ai-tools-page")
def ai_tools_page():
    return render_template("aitool.html")

@app.route("/about")
def about_page():
    return render_template("aboutus.html")

@app.route("/contact-page")
def contact_page():
    return render_template("contact.html")

@app.route("/profile")
def profile_page():
    return render_template("profile.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/register")
def register_page():
    return render_template("signup.html")

@app.route("/guidelines")
def guidelines_page():
    return render_template("guideline.html")


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Route not found",
        "message": "The requested URL does not exist"
    }), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "error": "Internal Server Error",
        "message": "Something went wrong on the server"
    }), 500


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

