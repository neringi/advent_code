from pathlib import Path
import math

HERE = Path(__file__).parent
INPUT_FILE = HERE / "day1_input.txt"    

# Part 1 AND Part 2

def read_numbers(path):
    """One whole number per line; blank lines are skipped."""
    return [int(line) for line in path.read_text().splitlines() if line.strip()]

def count_occurence(input):
    input.sort()
    print(input)
    arr = []
    count = []
    for i in input:
        if i in arr:
            idx = arr.index(i)
            count[idx]+=1
        else:
            arr.append(i)
            count.append(1)
    print(arr)
    print(count)
    check_highest(arr,count)
    check_lowest(arr,count)

# Part 1
def check_highest(numbers, count):
    highest_three = []

    for i in range(0, 3): 
        max_value = max(count)
        max_idx = count.index(max_value)
        max_number = numbers[max_idx]
        highest_three.append(max_number)
        count.pop(max_idx)
        numbers.pop(max_idx)

    res = math.prod(highest_three)  
    print('Highest three: ', highest_three)
    print('Multiplied: ', res)

### PART 2
def check_lowest(numbers, count):
    lowest_three = []

    for i in range(0, 3): 
        min_value = min(count)
        min_idx = count.index(min_value)
        min_number = numbers[min_idx]
        lowest_three.append(min_number)
        count.pop(min_idx)
        numbers.pop(min_idx)

    res = math.prod(lowest_three)  
    print('Lowest three: ', lowest_three)
    print('Multiplied: ', res)


    
numbers = read_numbers(INPUT_FILE)

print(f"read {len(numbers)} numbers from {INPUT_FILE.name}")
print(numbers)

count_occurence(numbers)


