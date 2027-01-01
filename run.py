"""Entry point: create the Flask app and run the development server."""

import os
from pathlib import Path

from flash_cards import create_app

app = create_app(Path(__file__).resolve().parent)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "false").lower() == "true"
    app.run(debug=debug, port=port)
