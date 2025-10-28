name = 'Bob'
def hello():
    print('Hello', name)

def add_three_numbers(a, b, c):
    if a != 0 and b != 0 and c != 0:
        return a + b + c
    else:
        return 'some is 0'

print(add_three_numbers(3, 2, 5))