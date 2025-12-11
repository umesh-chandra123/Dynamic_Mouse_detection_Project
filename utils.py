import os


def make_folder(path):
    """
    Make a new folder if it does not already exist.
    This helps to avoid errors when saving files.
    """
    # Check if folder is missing → create it
    if not os.path.exists(path):
        os.makedirs(path)
