# Program: Computing Hash, MAC, and HMAC for messages
import hashlib
import hmac

# Function to compute hash of a message
def compute_hash(message):
    sha256_hash = hashlib.sha256(message.encode()).hexdigest()
    md5_hash = hashlib.md5(message.encode()).hexdigest()
    return sha256_hash, md5_hash

# Function to compute simple MAC (by hashing key+message)
def compute_mac(message, key):
    data = key + message
    return hashlib.sha256(data.encode()).hexdigest()

# Function to compute HMAC
def compute_hmac(message, key):
    return hmac.new(key.encode(), message.encode(), hashlib.sha256).hexdigest()

# Main Program
def main():
    print("=== MAC, HASH and HMAC Computation ===\n")
    
    # Step 1: Input message
    message = input("Enter the message: ")
    secret_key = input("Enter the secret key: ")

    # Step 2: Compute Hashes
    sha256_hash, md5_hash = compute_hash(message)
    print("\n--- Hash Values ---")
    print("SHA-256 Hash :", sha256_hash)
    print("MD5 Hash     :", md5_hash)

    # Step 3: Compute MAC
    mac_value = compute_mac(message, secret_key)
    print("\n--- MAC Value ---")
    print("MAC (SHA-256 with Key+Message):", mac_value)
    # Step 4: Compute HMAC
    hmac_value = compute_hmac(message, secret_key)
    print("\n--- HMAC Value ---")
    print("HMAC (SHA-256):", hmac_value)

    print("\n✅ Hash ensures integrity.")
    print("✅ MAC ensures authenticity using a secret key.")
    print("✅ HMAC provides stronger authentication with key + hash.")

if __name__ == "__main__":
    main()
