
r"""Profile Card Generator."""
import os

from flask import Flask, jsonify, request

MAX_NAME = 60
MAX_BIO = 280
MAX_URL = 500

app = Flask(__name__)


@app.get("/")
def home():
    return app.send_static_file("index.html")


def validate(data):
    if not isinstance(data, dict):
        return None, {"form": "Send the profile as a JSON object."}

    errors = {}
    profile = {}

    fields = {
        "name": MAX_NAME,
        "bio": MAX_BIO,
        "image_url": MAX_URL
    }

    for field, limit in fields.items():
        value = data.get(field)

        if not isinstance(value, str):
            errors[field] = "This field must be a string."
            continue

        value = value.strip()

        if not value:
            errors[field] = "This field is required."
            continue

        if len(value) > limit:
            errors[field] = (
                f"Maximum {limit} characters allowed."
            )
            continue

        if field == "image_url" and not value.startswith("https://"):
            errors[field] = "Image URL must start with https://"
            continue

        profile[field] = value

    return profile, errors


@app.post("/profile")
def create_profile():
    profile, errors = validate(request.get_json(silent=True))

    if errors:
        return jsonify({"errors": errors}), 400

    return jsonify(profile), 200


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
