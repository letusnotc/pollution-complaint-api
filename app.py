from flask import Flask
from flasgger import Swagger
from routes.complaint_routes import complaint_bp

app = Flask(__name__)
Swagger(app)

app.register_blueprint(complaint_bp)

if __name__ == "__main__":
    app.run(debug=True)