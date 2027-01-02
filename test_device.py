from backend.services.device_service import (
    generate_device_token,
    hash_device_token
)

token1 = generate_device_token()
token2 = generate_device_token()

assert token1 != token2
print("UNIQUE TOKEN GENERATION SUCCESS")

hashed = hash_device_token(token1)

assert hashed != token1
assert len(hashed) == 64
print("TOKEN HASHING SUCCESS")

assert hash_device_token(token1) == hashed
print("TOKEN VERIFICATION SUCCESS")

assert hash_device_token(token2) != hashed
print("INVALID TOKEN REJECTION SUCCESS")

print("\nALL DEVICE TOKEN TESTS PASSED")