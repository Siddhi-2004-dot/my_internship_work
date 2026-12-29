marks = [78, 85, 90, 67, 88,
         76, 95, 82, 70, 89,
         92, 74, 81, 86, 79]
total = 0
l = len(marks)
largest = marks[0]
lowest = marks[0]
for mark in marks:
    total+=mark
# total
print("Total marks : ",total)
# average
print("Average marks : ",total/l)
# largest
for mark in marks:
    if mark > largest:
        mark = largest
print("Largest marks : ",largest)
# lowest
for mark in marks:
    if mark < lowest:
        mark = lowest
print("Lowest marks : ",lowest)
# slicing
print("First 10 marks : ",marks[:10])
#sorting 
for i in range(l):
    for j in range(i + 1, l):
        if marks[i] > marks[j]:
            temp = marks[i]
            marks[i] = marks[j]
            marks[j] = temp

print("Sorted list:", marks)