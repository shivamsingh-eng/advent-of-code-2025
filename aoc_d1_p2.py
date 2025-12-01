with open('aoc_d_1_input.txt') as input_file:
    inputs = [line.strip() for line in input_file.readlines()]

current_position = 50
count_zeroes = 0

for input in inputs:
    direction = input[0]
    steps = int(input[1:])

    if direction == 'R':
        count_zero = (current_position + steps) // 100
        current_position = (current_position + steps) % 100

    elif direction == 'L':
        flipped_current_position = (100 - current_position) % 100
        count_zero = (flipped_current_position + steps) // 100
        current_position = (current_position - steps) % 100 

    count_zeroes += count_zero



print(count_zeroes)