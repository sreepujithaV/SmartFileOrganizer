"""
organizer.py
Core file organization logic.
"""

import os
import shutil
from collections import defaultdict

from utils import get_category, get_unique_filename
from logger import log_message

move_history = []


def organize_files(folder_path):
    """
    Organize files inside folder_path.

    Returns:
        int: Number of files moved.
    """
    global move_history
    move_history.clear()

    moved = 0
    stats = defaultdict(int)

    for item in os.listdir(folder_path):
        source = os.path.join(folder_path, item)

        if os.path.isdir(source):
            continue

        category = get_category(item)
        destination_folder = os.path.join(folder_path, category)

        os.makedirs(destination_folder, exist_ok=True)

        unique_name = get_unique_filename(destination_folder, item)
        destination = os.path.join(destination_folder, unique_name)

        shutil.move(source, destination)

        move_history.append((source, destination))

        stats[category] += 1
        moved += 1

        log_message(f"Moved '{item}' -> '{category}'")

    return moved


def undo_last_operation():
    """
    Undo the previous organization.
    """
    global move_history

    for original, moved in reversed(move_history):
        if os.path.exists(moved):
            os.makedirs(os.path.dirname(original), exist_ok=True)
            shutil.move(moved, original)
            log_message(f"Undo: Restored '{os.path.basename(original)}'")

    move_history.clear()
