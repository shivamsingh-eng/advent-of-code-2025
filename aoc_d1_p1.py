count_zero = 0
current_position = 50

def move_right(steps):
    global current_position, count_zero
    current_position = (current_position + steps) % 100
    if current_position == 0:
        count_zero += 1

def move_left(steps):
    global current_position, count_zero
    current_position = (current_position - steps) % 100
    if current_position == 0:
        count_zero += 1

def check_left_right(line):
    line = line.strip()  
    direction = line[0]
    steps = int(line[1:])

    if direction == 'R':
        move_right(steps)
    else:
        move_left(steps)


with open("aoc_d_1_input.txt", "r") as f:
    for line in f:
        check_left_right(line)

print(count_zero)