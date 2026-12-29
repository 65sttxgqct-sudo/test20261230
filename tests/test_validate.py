import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import validate_payload

assert validate_payload({"text": "hello"}) is None
assert validate_payload({}) == "text is required"
assert validate_payload({"text": ""}) == "text is required"
assert validate_payload({"text": "x" * 1001}) == "text is too long"
assert validate_payload([]) == "payload must be an object"
print("ok")
