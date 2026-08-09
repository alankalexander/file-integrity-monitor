import hashlib
import json
import os

HASH_FILE = "file_hashes.json"


def calculate_hash(filename):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with open(filename, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        return None


def load_hashes():
    """Load previously stored hashes."""
    if not os.path.exists(HASH_FILE):
        return {}

    with open(HASH_FILE, "r") as file:
        return json.load(file)


def save_hashes(hashes):
    """Save hashes to JSON file."""
    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


def add_file():
    """Add a file and store its hash."""
    filename = input("Enter the file path: ").strip()

    if not os.path.isfile(filename):
        print("❌ File not found.")
        return

    file_hash = calculate_hash(filename)

    hashes = load_hashes()
    hashes[filename] = file_hash
    save_hashes(hashes)

    print("✅ File added successfully.")
    print("SHA-256:", file_hash)


def check_file():
    """Check whether a file has been modified."""
    filename = input("Enter the file path: ").strip()

    hashes = load_hashes()

    if filename not in hashes:
        print("❌ File is not being monitored.")
        return

    if not os.path.isfile(filename):
        print("⚠️ File no longer exists.")
        return

    current_hash = calculate_hash(filename)
    original_hash = hashes[filename]

    print("\nOriginal Hash:")
    print(original_hash)

    print("\nCurrent Hash:")
    print(current_hash)

    if current_hash == original_hash:
        print("\n✅ File is unchanged.")
    else:
        print("\n⚠️ WARNING: File has been modified!")


def show_files():
    """Display monitored files."""
    hashes = load_hashes()

    if not hashes:
        print("No files are currently being monitored.")
        return

    print("\nMonitored Files:")
    print("-" * 50)

    for filename, file_hash in hashes.items():
        print("File:", filename)
        print("Hash:", file_hash)
        print("-" * 50)


def main():
    while True:
        print("\n===================================")
        print("     FILE INTEGRITY MONITOR")
        print("===================================")
        print("1. Add file")
        print("2. Check file integrity")
        print("3. Show monitored files")
        print("4. Exit")
        print("===================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_file()

        elif choice == "2":
            check_file()

        elif choice == "3":
            show_files()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()