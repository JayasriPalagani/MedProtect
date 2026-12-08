import base64
import json


def generate_token(patient_data):
    data = json.dumps(patient_data)

    token = base64.urlsafe_b64encode(
        data.encode("utf-8")
    ).decode("utf-8")

    return token


def decode_token(token):
    data = base64.urlsafe_b64decode(
        token.encode("utf-8")
    ).decode("utf-8")

    return json.loads(data)