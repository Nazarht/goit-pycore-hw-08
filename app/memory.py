import pickle
from .states import AddressBook
import os
from .config import DATA_DIR, FILE_NAME

SAVE_FILE_PATH = os.path.join(DATA_DIR, FILE_NAME)

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def save_data(book, filename=SAVE_FILE_PATH):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename=SAVE_FILE_PATH):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook() 
