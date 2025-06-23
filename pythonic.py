import sys
my_dict = {'a': 1, 'b': 2}
print(sys.getsizeof(my_dict))
print(sys.getsizeof(my_dict['a']))

d = {}
for i in range(50):
    d[i] = i
    print(f'{i+1} entries, size in memory: {sys.getsizeof(d)} bytes')  