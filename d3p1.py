
ans=0

def find_highest_number(number):
    maximum = 0
    for i in range(len(number)):
        for j in range(i + 1, len(number)):
            a = int(number[i])
            b = int(number[j])
            current_max=(a*10)+b
            if current_max > maximum:
                maximum = current_max
    return maximum


with open('input.txt') as input_file:
    for line in input_file:
        number=line.strip()
        ans+=find_highest_number(number)


print(ans)
