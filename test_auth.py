from uuid import uuid4

from backend.services.auth_service import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)

password = "HybridNAS@123"

# Test 1: Password hashing
hashed = hash_password(password)

assert hashed != password
print("PASSWORD HASHING SUCCESS")


# Test 2: Correct password
assert verify_password(password, hashed)

print("PASSWORD VERIFICATION SUCCESS")


# Test 3: Incorrect password
assert not verify_password("WrongPassword", hashed)

print("INVALID PASSWORD REJECTION SUCCESS")


# Test 4: JWT generation
user_id = str(uuid4())

token = create_access_token(user_id)

print("JWT GENERATION SUCCESS")


# Test 5: JWT validation
decoded = decode_access_token(token)

assert decoded["sub"] == user_id

print("JWT VALIDATION SUCCESS")

print("\nALL AUTHENTICATION TESTS PASSED")