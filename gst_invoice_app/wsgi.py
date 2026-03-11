"""
WSGI entry point for production deployment.
This file serves as the interface between the web server and the Flask application.
"""

from app import app

if __name__ == "__main__":
    app.run()

