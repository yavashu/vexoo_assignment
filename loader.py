def load_document(file_path):

    # just reading from a text file for now
    # keeping it simple, might handle pdf or other formats later if needed

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return text