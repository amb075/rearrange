#!/usr/bin/env python3
from datetime import datetime
import random

# Get the current local date and time
now = datetime.now()

# Format as YYYY-MM-DD HH:MM:SS
formatted_datetime = now.strftime("%Y-%m-%d %H:%M:%S")

print("Current Date and Time:", formatted_datetime)

name = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
lastName = ["Smith", "Johnson", "Williams", "Brown", "Jones"]

count = 25  # Number of names to generate
full_names = []

for _ in range(count):
    first = random.choice(name)
    last = random.choice(lastName)
    full_names.append(f"{first} {last}")

for person in full_names:
    print(person)
