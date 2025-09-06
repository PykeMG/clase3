from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config

def create_app():
    """Factory function to create Flask app instance"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Register blueprints
    from routes import main_bp
    app.register_blueprint(main_bp)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=4321)
