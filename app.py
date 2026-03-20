data = []

def create():
    item = input("Enter item: ")
    data.append(item)
    print("Item added!")

def read():
    print("Data:", data)

def update():
    index = int(input("Enter index: "))
    if index < len(data):
        data[index] = input("Enter new value: ")
        print("Updated!")
    else:
        print("Invalid index")

def delete():
    index = int(input("Enter index: "))
    if index < len(data):
        data.pop(index)
        print("Deleted!")
    else:
        print("Invalid index")

while True:
    print("\n1.Create 2.Read 3.Update 4.Delete 5.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        create()
    elif choice == '2':
        read()
    elif choice == '3':
        update()
    elif choice == '4':
        delete()
    elif choice == '5':
        break
    else:
        print("Invalid choice")
