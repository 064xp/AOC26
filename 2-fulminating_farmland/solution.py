"""
Drawing board
-----

roygbvroygbvroygbv

612345
roygbv
^

561234
roygbv
 ^

456123
roygbv
  ^

positions = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}

# Subtraction solution

current_position = positions[current_color]

if current_position < positions[instruction]:
    distance = positions[instruction] - current_position
else:
    # y = 3 ; o = 2
    #             6                     3         -      2
    #                                             1
    distance = len(positions) - (current_position - positions[instruction])
    # distance = 6 - 1 = 5

"""


colors = {c: i+1 for i, c in enumerate("roygbv")}
total_colors = len(colors)
def get_final_distance(instructions: "List[str]", initial_color="r") -> "int":
    global colors
    global total_colors
    total_distance = 0
    current_color = initial_color

    for instruction in instructions:
        current_position = colors[current_color]
        instruction_position = colors[instruction]

        if current_position < instruction_position:
            distance = instruction_position - current_position
        else:
            distance = total_colors - (current_position - instruction_position)

        total_distance += distance
        current_color = instruction

    return total_distance

def get_optimal_instructions(instructions):
    """
    I know there's a better way to do this, but I should be asleep and I'm having a hard
    time thinking straight.

    Will come back to this... maybe
    """
    instructions_left = instructions.copy()
    optimal_instructions = []
    current_color = "r"

    while instructions_left:
        instruction_distances = [get_final_distance([i], current_color) for i in instructions_left]

        max_distance_index = 0
        for i in range(len(instruction_distances)):
            if instruction_distances[i] > instruction_distances[max_distance_index]:
                max_distance_index = i

        current_optimal_instruction = instructions_left[max_distance_index]
        optimal_instructions.append(current_optimal_instruction)
        instructions_left.pop(max_distance_index)
        current_color = current_optimal_instruction

    return optimal_instructions


if __name__ == "__main__":
    instructions = []
    with open("input") as f:
        instructions = list(f.read().strip())

    part1_result = get_final_distance(instructions)
    print("Part 1 result")
    print(part1_result)

    optimal_instructions = get_optimal_instructions(instructions)
    part2_result = get_final_distance(optimal_instructions)
    print("Part 2 result")
    print(part2_result)
