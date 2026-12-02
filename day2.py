from pathlib import Path
import math

HERE = Path(__file__).parent
INPUT_FILE = HERE / "day2_input.txt"    

# Part 1 

waypoint = 'roygbv'
# program = 'vbgyor' #30
program = INPUT_FILE.read_text()

arr = list(waypoint)
program_arr = list(program)

print(arr)
print(program_arr)

total = 0 
current = 0
for i in program_arr:
    target = arr.index(i)
    moves = (target - current) % 6 
   
    if moves == 0:
        moves = 6
   
    total += moves
      
    current = target 

    # print('colour ', i)
    # print('target ', target)
    # print('moves ', moves)
    # print('running total ', total)

print(total)
