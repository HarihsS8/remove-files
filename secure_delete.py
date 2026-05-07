#!/usr/bin/env python3
"""
Secure File Deletion Script

This script permanently deletes a file by overwriting it with random data
multiple times before removing it from the filesystem.
"""

import os
import sys
import random

def secure_delete(file_path, passes=3):
    """
    Securely delete a file by overwriting it with random data.

    Args:
        file_path (str): Path to the file to delete
        passes (int): Number of overwrite passes (default: 3)

    Returns:
        bool: True if successful, False otherwise
    """
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return False

    if not os.path.isfile(file_path):
        print(f"Error: '{file_path}' is not a regular file.")
        return False

    try:
        # Get file size
        file_size = os.path.getsize(file_path)

        # Overwrite the file multiple times with random data
        with open(file_path, 'wb') as f:
            for pass_num in range(passes):
                print(f"Overwriting pass {pass_num + 1}/{passes}...")
                # Generate random data
                random_data = bytearray(random.getrandbits(8) for _ in range(file_size))
                f.write(random_data)
                f.flush()
                os.fsync(f.fileno())  # Force write to disk

        # Finally, delete the file
        os.remove(file_path)
        print(f"File '{file_path}' has been securely deleted.")
        return True

    except PermissionError:
        print(f"Error: Permission denied for file '{file_path}'.")
        return False
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

def main():
    if len(sys.argv) != 2:
        print("Usage: python secure_delete.py <file_path>")
        print("Example: python secure_delete.py /path/to/secret/file.txt")
        sys.exit(1)

    file_path = sys.argv[1]
    
    print("WARNING: This script will permanently delete the file by overwriting it with random data multiple times.")
    print("This action cannot be undone. Use with extreme caution!")
    print()
    
    success = secure_delete(file_path)

    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()