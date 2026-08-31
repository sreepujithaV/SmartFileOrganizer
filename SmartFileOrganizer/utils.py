import os
from config import FILE_TYPES, OTHER_FOLDER


def get_extension(filename):
    """Return the lowercase extension of a filename."""
    return os.path.splitext(filename)[1].lower()


def get_category(filename):
    """Return the destination category based on file extension."""
    ext = get_extension(filename)

    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category

    return OTHER_FOLDER


def get_unique_filename(destination_folder, filename):
    """
    Prevent overwriting existing files by appending (1), (2), etc.
    """
    name, ext = os.path.splitext(filename)
    candidate = filename
    counter = 1

    while os.path.exists(os.path.join(destination_folder, candidate)):
        candidate = f"{name}({counter}){ext}"
        counter += 1

    return candidate
