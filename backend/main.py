from flask import Flask

from routes.eventos_routes import eventos_bp

app = Flask(__name__)
app.register_blueprint(eventos_bp)

if __name__ == "__main__":
    app.run(debug = True)
