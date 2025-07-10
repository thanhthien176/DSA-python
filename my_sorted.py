import time

def bubble_sort(my_list):
    for i in range(len(my_list) - 1, 0 ,-1):
        for j in range(i):
            if my_list[j] > my_list[j+1]:
                temp = my_list[j]
                my_list[j] = my_list[j+1]
                my_list[j+1] = temp
    return my_list

def my_sort(my_list):
    for i in range(len(my_list)-1):
        for j in range(i+1, len(my_list)):
            if my_list[i] > my_list[j]:
                my_list[i], my_list[j] = my_list[j], my_list[i]
    
    return my_list

def selected_sort(numbers):
    
    for i in range(len(numbers)-1):
        min_index = i
        for j in range(i+1, len(numbers)):
            if numbers[min_index] > numbers[j]:
                min_index = j
        if i != min_index:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers

my_list = [54,34,23,21,19,17,15,13, 9, 7, 5,3,54,43,5,43,35,6,32,4,43,2,53,42,34,2,4,5,6,7,3,4,54,3,5,6,4,53,45,3,4,54,34,23,21,19,17,15,13, 9, 7, 5,3,54,43,5,43,35,6,32,4,43,2,53,42,34,2,4,5,6,7,3,4,54,3,5,6,4,53,45,3,454,34,23,21,19,17,15,13, 9, 7, 5,3,54,43,5,43,35,6,32,4,43,2,53,42,34,2,4,5,6,7,3,4,54,3,5,6,4,53,45,3,454,34,23,21,19,17,15,13, 9, 7, 5,3,54,43,5,43,35,6,32,4,43,2,53,42,34,2,4,5,6,7,3,4,54,3,5,6,4,53,45,3,454,34,23,21,19,17,15,13, 9, 7, 5,3,54,43,5,43,35,6,32,4,43,2,53,42,34,2,4,5,6,7,3,4,54,3,5,6,4,53,45,3,4]
my_list = sorted(my_list,reverse=True)
start01 = time.time()
print(bubble_sort(my_list))
end01 = time.time()
start02 = time.time()
print(my_sort(my_list))
end02 = time.time()
start03 = time.time()
print(selected_sort(my_list))
end03 = time.time()

bubble_sort_time = end01 -start01
my_sort_time = end02 - start02
selected_sort_time = end03 - start03
print(selected_sort_time/my_sort_time)
print(bubble_sort_time/my_sort_time)


