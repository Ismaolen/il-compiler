import json

def save_data_in_json_format(data, filename):
    """
    Saves data to a file in JSON format.
    :param data: Data to be saved (typically a dictionary).
    :param filename: Path to the file where data should be saved.
    """
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data saved to {filename}")

def load_data_from_json(filename):
    """
    Loads data from a file in JSON format.
    :param filename: Path to the file from which data should be loaded.
    :return: Data loaded from the file (typically a dictionary).
    """
    with open(filename, 'r') as file:
        data = json.load(file)
    print(f"Data loaded from {filename}")
    return data


def load_file(filename):
    # Open the source code file and read its content
    with open(filename, 'r') as file:
        source_text = file.read()
    return source_text

