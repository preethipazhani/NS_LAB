import hashlib

# Function to calculate MD5 hash of a given file
def calculate_md5(filename):
    md5 = hashlib.md5()
    with open(filename, "rb") as f:
        while True:
            data = f.read(4096)   # Read file in 4KB chunks
            if not data:
                break
            md5.update(data)
    return md5.hexdigest()

# Main program
def main():
    print("=== MD5 Collision Demonstration ===")

    # Two different files with the same MD5 (collision examples)
    file1 = "md5_collision1.bin"
    file2 = "md5_collision2.bin"

    # Calculate MD5 hashes
    hash1 = calculate_md5(file1)
    hash2 = calculate_md5(file2)

    # Display results
    print("\nFile 1:", file1)
    print("MD5 Hash of File 1:", hash1)

    print("\nFile 2:", file2)
    print("MD5 Hash of File 2:", hash2)

    # Compare results
    if hash1 == hash2:
        print("\n✅ Both files have the SAME MD5 hash value (collision detected).")
    else:
        print("\n❌ Files have different MD5 hashes (no collision).")

if __name__ == "__main__":
    main()

