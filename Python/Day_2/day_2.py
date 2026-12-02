# Input file
with open('input.txt','r') as f:
    inp = f.read()

# encode values
encoded = (
    inp.replace('r','0')
        .replace('o','1')
        .replace('y','2')
        .replace('g','3')
        .replace('b','4')
        .replace('v','5'))


# make a function to loop through and count moves
def counter_function(input):
    # set starter values
    old = '0'
    counter = 0

    # replace first character with a 6 if it's an 'r'
    if input[0]=='0':
        if isinstance(input, str):
            input = '6'+input[1:] 
        elif isinstance(input, list):
            input.insert(0, '6')

    # Loop through and update counter 
    for val in input:
        if int(val) <= int(old):
            diff = 6 - (int(old) - int(val))
            counter += diff
        else:
            diff = (int(val) - int(old))
            counter += diff
        old = val
    return counter

part1 = counter_function(encoded)

print(f'Part 1 answer is: {part1}')

# Part 2

# make 'r' most valuable
updated = encoded.replace('0','6')
# convert to a list
list_encoded = list(updated)
# sort the list
sorted_list = sorted(list_encoded, reverse=True)
# put 'r' back to 9
reverted = list(map(lambda x: '0' if x == '6' else x, sorted_list))

# Google did the above in 1 line:
# reverted = sorted(encoded, key=lambda x: '6' if x == '0' else x, reverse=True)

part2 = counter_function(reverted)
print(f'Part 2 answer is: {part2}')  