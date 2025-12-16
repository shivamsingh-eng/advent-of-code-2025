ans = 0


def find_highest_number_of_12(number):
    n = len(number)
    k = 12
    max_value = 0

    result = []
    start = 0

    for remaining in range(k, 0, -1):

        end = n - remaining + 1

        best_digit = "-1"
        best_index = -1

        for i in range(start, end):
            if number[i] > best_digit:
                best_digit = number[i]
                best_index = i

        result.append(best_digit)
        start = best_index + 1

    return int("".join(result))


with open("input.txt") as file:
    for line in file:
        num = line.strip()
        ans += find_highest_number_of_12(num)

print(ans)
