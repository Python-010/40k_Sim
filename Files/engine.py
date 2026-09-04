# engine.py
import json

def select(choices):
    answer = None
    if len(choices) > 1:
        while answer not in range(len(choices)):
            try:
                answer = int(input(f"Choose one of the following by typing a list index "
                                   f"({", ".join(list(map(str, range(len(choices)))))}): {choices}\n"))
            except ValueError:
                pass
    else:
        answer = 0
    return choices[answer]

def write(data, names, filename):
    with open(f"JSONS/{filename}.json", "r") as file:
        whole_data = json.load(file)
    edited_data = whole_data
    for i in names[:-1]:
        edited_data = edited_data[i]
    edited_data[names[-1]] = data
    with open(f"JSONS/{filename}.json", "w") as file:
        json.dump(whole_data, file, indent=4)