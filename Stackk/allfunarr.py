top = -1
max = 5
arr = [0] * max

def push(ele):
    global top
    if top == max - 1:
        print("Stack Overflow")
        return
    top += 1
    arr[top] = ele
    print(ele, "inserted")
def pop():
    global top
    if top == -1:
        print("Stack Underflow")
        return
    print("Deleted element =", arr[top])
    top -= 1
def peek():
    if top == -1:
        print("No element")
        return

    print("Top element =", arr[top])

def display():
    if top == -1:
        print("No element")
        return

    print("Stack elements:")
    i = top
    while i >= 0:
        print(arr[i])
        i -= 1
choice = int(input("1:Push\n2:Pop\n3:Peek\n4:Display\n5:Exit\nEnter choice: "))
while choice != 5:
    if choice == 1:
        ele = int(input("Enter element: "))
        push(ele)
    elif choice == 2:
        pop()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    else:
        print("Invalid Choice")
    choice = int(input("\nEnter choice: "))