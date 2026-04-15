# Secure File Deletion Tool

This tool provides a script to permanently delete files by securely overwriting them with random data before removal.

## Features

- Overwrites files multiple times with random data (3 passes by default)
- Forces data to disk to ensure overwrite
- Handles errors gracefully
- Cross-platform (works on Linux, macOS, Windows)

## Usage

### Command Line

```bash
python3 secure_delete.py <file_path>
```

Or if executable:

```bash
./secure_delete.py <file_path>
```

### Example

```bash
python3 secure_delete.py /path/to/secret/document.pdf
```

## Warning

⚠️ **This action is irreversible!** The file will be permanently deleted and cannot be recovered.

- Make sure you have the correct file path
- The script requires write permissions to the file
- For directories, use standard tools like `rm -rf` (not secure)

## Requirements

- Python 3.x
- Standard library only (no external dependencies)

## How it works

1. Checks if the file exists and is a regular file
2. Overwrites the file content with random bytes (3 passes)
3. Forces the writes to disk using `fsync()`
4. Removes the file from the filesystem

This makes recovery extremely difficult or impossible with standard data recovery tools.
