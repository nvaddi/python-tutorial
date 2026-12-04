# def test(name):
#     print("Hi ",name)

# test("Niranjan")    

def calc(a,b):
    return a+b, a-b, a*b

add,sub,mul=calc(20,5)
print(add, sub, mul)


list1 = [10,20,30]
list2 = [15,26,10]

def calc1(numbers, listName):
    print(f'Min of {listName}:', min(numbers))
    print(f'Max of {listName}:', max(numbers))
    print(f'Sum of {listName}:', sum(numbers))

    
calc1(list1, listName='list1')
print('-------------------')
calc1(list2, listName='list2')