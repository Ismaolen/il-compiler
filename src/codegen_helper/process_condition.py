



def countList(lst):
    """
    Counts the number of lists within a list and returns the position and length of each list.
    :param lst: List containing potentially nested lists.
    :return: List of tuples where each tuple contains the index of the list within the outer list and the number of elements in the list.
    """
    result = []
    for index, item in enumerate(lst):
        if isinstance(item, list):
            label, last_label = get_next_or_label(lst, index)
            result.append((index, len(item), label, last_label))

    return result

def get_next_or_label(liste: list, start_index: int):
    or_label = ""
    is_last_block_in_or = 0
    for index, item in enumerate(liste[start_index:], start=start_index):
        if isinstance(item, list):
            is_last_block_in_or += 1
            continue
        elif (item.strip()).startswith("OR_TRUE_"):
            # print(f"Index: {index}, Wert: {(item.strip()).strip(':')}")
            if is_last_block_in_or == 1:
                or_label = (item.strip()).strip(':'),  "last_block_in_or"
            else:
                or_label = (item.strip()).strip(':'), None
            break
    if or_label is "" and is_last_block_in_or == 1:
        return "no_or_label_more", "last_block"
    elif or_label is "":
        return "no_or_label_more", None
    else:
        return or_label


'''
[(5, 4, next_or_label), (10, 4, next_or_label, last_element_vor_next_or_label), (17, 4, next_or_label),
 (20, 3, next_or_label),
 (27, 4, next_or_label, last_element_vor_next_or_label),
 (33, 3, next_or_label), (39, 4, next_or_label, no_or_label_more)]
Beispiel:
[(5, 4, 'OR_TRUE_2'), (10, 4, ('OR_TRUE_2', 'last_block_in_or')),
 (17, 4, 'OR_TRUE_1'), (20, 3, 'OR_TRUE_1'), (27, 4, ('OR_TRUE_1', 'last_block_in_or')),
 (33, 3, 'no_or_label_more'), (39, 4, ('no_or_label_more', 'last_block'))]
'''




def get_and_increment_first_or_label(condition_list: list):
    # Teile den String an den Unterstrichen
    if condition_list[0][2].startswith('OR_TRUE_'):
        parts = condition_list[0][2].split('_')

        # Überprüfe, ob der String korrekt formatiert ist und genügend Teile enthält
        if len(parts) == 4 and parts[0] == "OR" and parts[2].isdigit():
            # Erhöhe die mittlere Zahl um 1
            middle_number = int(parts[2]) + 1

            # Setze den String mit der erhöhten Zahl wieder zusammen
            updated_string = f"{parts[0]}_{parts[1]}_{middle_number}_{parts[3]}"
            print(updated_string)
        else:
            print("Format des Strings ist ungültig oder unerwartet")
    # print(condition_list)


# Helper dictionaries for jump commands and comparison codes
comparison_code = {
    '==': 'je',
    '!=': 'jne',
    '<': 'jl',
    '>': 'jg',
    '<=': 'jle',
    '>=': 'jge'
}
comparison_code_revers = {
    '==': 'jne', # Springe, wenn nicht gleich
    '!=': 'je', # Springe, wenn gleich
    '<': 'jg', # Springe, wenn nicht kleiner
    '>': 'jl',
    '<=': 'jge',
    '>=': 'jle'
}
commands_revers = {
    'jne': 'je',
    'je': 'jne',
    'jg': 'jl',
    'jl': 'jg',
    'jge': 'jle',
    'jle': 'jge',
    'jz': 'jnz',
    'jnz': 'jz'
}
# jnz Springe wenn das Ergebnis der Test-Operation nicht 0 True ist (rax war nicht 0)
# jz  Springe wenn das Ergebnis der Test-Operation 0 False ist  (rax war 0)


