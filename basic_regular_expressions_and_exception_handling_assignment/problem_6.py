def read_with_fallback(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File not found. Creating a new file...")
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("")
        return ""

