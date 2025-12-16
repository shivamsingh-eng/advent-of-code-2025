def check_invalid(number):
    s = str(number)
    length = len(s)

    if length % 2 != 0:
        return False

    half = length // 2
    return s[:half] == s[half:]


def check_range(start, end, invalid_list):
    start = int(start)
    end = int(end)

    for num in range(start, end + 1):
        if check_invalid(num):
            invalid_list.append(num)



with open('input.txt') as input_file:
    content = input_file.read()

items = [x.strip() for x in content.split(",")]

invalid_list = []

for item in items:
    start, end = item.split("-")
    check_range(start, end, invalid_list)

print("Invalid IDs:", invalid_list)
print("Sum =", sum(invalid_list))
