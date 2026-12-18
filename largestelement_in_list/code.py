#code to print the largest number in the list
numbers = [12,14,15,16,29,30]

largest = numbers[0]

for num in numbers:
   if num > largest:
       largest = num
print("largest number", largest)
