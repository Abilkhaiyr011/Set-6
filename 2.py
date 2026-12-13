
file = open("mailbox.txt", "r")

numbers = set()

for line in file:
    if "Details:" in line:
        if "rev=" in line:
            number = line.split("rev=")[1]
            number = number.split()[0]
            numbers.add(number)

file.close()

numbers = sorted(numbers, key=int)

file = open("output.txt", "w")

for n in numbers:
    file.write(n + "\n")

file.close()

print("Дайын!")
