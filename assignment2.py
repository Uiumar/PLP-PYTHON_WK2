# Q1: Create an empty list
my_list = []

# Q2: Append elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Q3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)

# Q4: Extend with [50, 60, 70]
my_list.extend([50, 60, 70])

# Q5: Remove the last element
del my_list[-1]

# Q6: Sort in ascending order
my_list.sort()

# Q7: Find and print the index of 30
index_of_30 = my_list.index(30)

# Print final list and index
print("Final list:", my_list)
print("Index of 30:", index_of_30)
