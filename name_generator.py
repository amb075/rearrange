import random

def generate_names(name, lastName, count):
    full_names = []
    for _ in range(count):
        first = random.choice(name)
        last = random.choice(lastName)
        full_names.append(f"{first} {last}")
    return full_names

if __name__ == "__main__":
    name = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
    lastName = ["Smith", "Johnson", "Williams", "Brown", "Jones"]
    print(generate_names(name, lastName, 25))
