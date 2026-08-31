# Image-Editor-
Path Management: Uses Python's pathlib.Path to handle OS file paths reliably across Windows, macOS, and Linux.  File Validation: Checks for valid image file extensions (.jpg, .png, etc.) before opening, ignoring system files like .DS_Store or non-image documents.  Memory Safety: Uses a context manager (with Image.open(...)) to ensure files open and
