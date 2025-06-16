class Stack():
    def __init__(self):
        self.stack_list = []
    
    def push(self, value):
        self.stack_list.append(value)
    
    def pop(self):
        if not self.stack_list:
            return None
        return self.stack_list.pop()
    
    def peek(self):
        if self.is_empty():
            return None
        else:
            return self.stack_list[-1]

    
    def is_empty(self):
        return len(self.stack_list) == 0
    
    def __str__(self):
        temp = 'bottom'
        for item in self.stack_list:
            temp += "->"+ str(item)  
        return temp
    
def is_balanced_parentheses(text):
    stack_list = Stack()
    for char in text:
        if char == "(":
           stack_list.push(char)
        elif char == ")":
            if stack_list.is_empty():
                return False
            stack_list.pop()
    return stack_list.is_empty()




def test_is_balanced_parentheses():
    try:
        assert is_balanced_parentheses('((()))') == True
        print('Test case 1 passed')
    except AssertionError:
        print('Test case 1 failed')

    try:
        assert is_balanced_parentheses('()') == True
        print('Test case 2 passed')
    except AssertionError:
        print('Test case 2 failed')

    try:
        assert is_balanced_parentheses('(()())') == True
        print('Test case 3 passed')
    except AssertionError:
        print('Test case 3 failed')

    try:
        assert is_balanced_parentheses('(()') == False
        print('Test case 4 passed')
    except AssertionError:
        print('Test case 4 failed')

    try:
        assert is_balanced_parentheses('())') == False
        print('Test case 5 passed')
    except AssertionError:
        print('Test case 5 failed')

    try:
        assert is_balanced_parentheses(')(') == False
        print('Test case 6 passed')
    except AssertionError:
        print('Test case 6 failed')

    try:
        assert is_balanced_parentheses('') == True
        print('Test case 7 passed')
    except AssertionError:
        print('Test case 7 failed')

    try:
        assert is_balanced_parentheses('()()()()') == True
        print('Test case 8 passed')
    except AssertionError:
        print('Test case 8 failed')

    try:
        assert is_balanced_parentheses('(())(())') == True
        print('Test case 9 passed')
    except AssertionError:
        print('Test case 9 failed')

    try:
        assert is_balanced_parentheses('(()()())') == True
        print('Test case 10 passed')
    except AssertionError:
        print('Test case 10 failed')

    try:
        assert is_balanced_parentheses('((())') == False
        print('Test case 11 passed')
    except AssertionError:
        print('Test case 11 failed')

test_is_balanced_parentheses()

# Sort stack
def sort_stack(input_stack):
    count = 0
    sorted_stack = Stack()
    while not input_stack.is_empty():
        current = input_stack.pop()
        while not sorted_stack.is_empty() and current < sorted_stack.peek():
            count += 1
            input_stack.push(sorted_stack.pop())
        sorted_stack.push(current)
        
    while not sorted_stack.is_empty():
        input_stack.push(sorted_stack.pop())
        # count += 1
    return count


input_stack = Stack()
input_stack.push(10)
input_stack.push(11)
input_stack.push(12)
input_stack.push(13)
input_stack.push(14)
input_stack.push(15)
input_stack.push(16)
input_stack.push(17)
input_stack.push(18)
input_stack.push(19)
input_stack.push(20)
input_stack.push(21)
input_stack.push(22)
input_stack.push(23)




print(input_stack)
count = sort_stack(input_stack)
print(count)
print(input_stack)



