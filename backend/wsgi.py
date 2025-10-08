import os, sys
# Ensure this file's directory is on the import path (so 'app' is importable)
sys.path.append(os.path.dirname(__file__))

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
