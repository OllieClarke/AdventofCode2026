from collections import Counter

# Input file
with open('input.txt','r') as f:
    input = f.read()

# convert to list of integers 
input = list(map(int,input.split(', ')))

# Part 1 multiply the 3 most common values
mc = Counter(input).most_common(3)

# loop through 3 values taking first bit of tuple and multiplying it
p1 = 1
for val in mc:
    p1 *= val[0]

# write answer in nice format
ans1 = f'Part 1 answer is: {p1}'


# Part 2 multiply the 3 least common values

# Count how many of each value there are
cnt = Counter(input)

# Sort in ascending order by count (returns a list of tuples)
sorted_items = sorted(cnt.items(), key=lambda x: x[1])

# just keep first 3
lc = sorted_items[:3]

# loop through 3 values taking first bit of tuple and multiplying it
p2 = 1
for val in lc:
    p2 *= val[0]

# write answer in nice format
ans2 = f'Part 2 answer is: {p2}'

# output
print(ans1)
print(ans2)
