import hmac, hashlib, json

SECRET = b"northstar_secret_key"

def verify_and_parse_webhook(payload_bytes, signature_header):
    expected_sig = hmac.new(SECRET, payload_bytes, hashlib.sha256).hexdigest()
    if hmac.compare_digest(expected_sig, signature_header):
        return json.loads(payload_bytes)
    raise ValueError("Invalid webhook signature!")

test_data = json.dumps({"sku": "SKU-BOOTS-09", "quantity": 25}).encode()
test_sig = hmac.new(SECRET, test_data, hashlib.sha256).hexdigest()
print("Verified Payload:", verify_and_parse_webhook(test_data, test_sig))