import io

# PART ONE
# Input: list of container IDs
# Output: product of the three most common IDs

input = open('Day1_input.txt', 'r').read()
ID_list = [int(x) for x in input.split()]

# use ID_list entires as keys in a hash table
# and then find largest elements

ID_table = dict()

for i in ID_list:
    ID_table[i] = ID_table.get(i, 0) + 1

freq = sorted(ID_table.items(), key=lambda kv: kv[1], reverse=True)
(a, _), (b, _), (c, _) = freq[:3]

print(a*b*c)

#PART TWO
# Output: product of the three least common IDs
(a, _), (b, _), (c, _) = freq[-3:]

print(a*b*c)
