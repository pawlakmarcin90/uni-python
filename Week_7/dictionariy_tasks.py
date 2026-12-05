""" def pattern():
    sequences = {'Short Sequence':3, 'Medium Sequence':2, 'Long Sequence':1}
    return sequences

def run():
    print(pattern())

run()

wedding = {"Cake":1, "Car":1, "Ribbons":100}

for key in wedding.keys():
    print("Keys:\n")
    print(key)

def display_keys(data):
    for key in data:
        print(key)

def display_values(data):
    for value in data.values():
        print(value)


def display_items(data):
    for key, value in data.items():
        print(f"{key}: {value}")

def run():
    wedding = {'Short Sequence':3, 'Medium Sequence':2, 'Long Sequence':1}
    display_keys(wedding)
    display_values(wedding)
    display_items(wedding)

run() """

def short_patters():
    pattern = {
        "sequence":"101",
        "occurrences":5
    }
    return pattern
def medium_pattern():
    pattern = {
        "sequence":"111000",
        "occurrences": 25
    }
    return pattern

def long_patters():
    pattern = {
        "sequence":"1100110011001100",
        "occurrences":50
    }
    return pattern

def run_task3():
    print("Analysing patterns...")
    short = short_patters()
    medium = medium_pattern()
    long = long_patters()

    print("Short pattern:", short)
    print("Medium pattern:", medium)
    print("Long pattern:", long)

run_task3()