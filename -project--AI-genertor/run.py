import os
from app import app

if __name__ == "__main__":
    # Ensure tables are created (already handled in app.py context but good for clarity)
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
