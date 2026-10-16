def partition(array, low, high):
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] >= pivot:
            i = i + 1
            (array[i], array[j]) = (array[j], array[i])
    (array[i + 1], array[high]) = (array[high], array[i + 1])
    return i + 1

def quickSort(array, low, high):
    stack = [(low, high)]
    while len(stack) > 0:
        low, high = stack.pop()
        if low < high:
            pi = partition(array, low, high)
            stack.append((low, pi - 1))
            stack.append((pi + 1, high))


# load data
data = []
with open("p2.txt", 'r') as fin:
    for line in fin:
        line = line.strip()
        # skip blank lines or anything thats not a number so int() doesnt crash
        if line == "":
            continue
        try:
            data.append(int(line))
        except ValueError:
            print("Skipping bad line:", line)

print("Unsorted Array")
print(len(data), "items")

size = len(data)
quickSort(data, 0, size - 1)

#checking the sort actually worked
for i in range(0, len(data) - 1):
    if data[i] < data[i + 1]:
        print("Sort didnt work at spot", i)
        break

print("Sorted Array (descending)")
print("Largest:", data[0], " Smallest:", data[-1])

#counting the duplicates and stopping at len - 1 so data[i+1] doesnt go past the end of the list (this was the crash)
# keyed by the actual value now so you can see which numbers repeat and how many extra times

duplicates = {}

for i in range(0, len(data) - 1):
    if data[i] == data[i + 1]:
        if data[i] not in duplicates:
            duplicates[data[i]] = 1
        else:
            duplicates[data[i]] += 1

count_duplicates = 0
for c in duplicates.values():
    count_duplicates += c

print("Found", count_duplicates, "duplicates")
print(len(duplicates), "different numbers show up more than once")
