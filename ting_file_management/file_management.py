import sys


def txt_importer(path_file):
    try:
        # Verifies if the file path ends with ".txt" extension
        if not path_file.endswith(".txt"):
            print("Formato inválido", file=sys.stderr)
        # Tries to open the file in read mode with utf-8 encoding
        with open(path_file, encoding="utf-8", mode="r") as file:
            # Splits the file content by new line
            content = file.read().split("\n")
            return content
    except FileNotFoundError:
        # If the file is not found, prints the error message
        print(f"Arquivo {path_file} não encontrado", file=sys.stderr)
