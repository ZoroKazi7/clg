class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        
class Node:
    def __init__(self, roll, name, marks):
        self.prev = None
        self.data = Student(roll, name, marks)
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def add(self, roll, name, marks):
        newNode = Node(roll, name, marks)
        #first node
        if self.head == None:
            self.head = self.tail = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode
            
    def search(self, roll):
        q = self.head
        while q != None:
            if q.data.roll == roll:
                return q
            q = q.next
        #if not found
        return None
        
    def delete(self, ref):
        if ref == self.head:
            self.head = self.head.next
        if ref == self.tail:
             self.tail = self.tail.prev     
        
        if ref.prev != None:
            ref.prev.next = ref.next
        if ref.next != None:
            ref.next.prev = ref.prev
        print(f'Record of student with roll : {ref.data.roll} is deleted...')
        del ref

    def update(self, ref):
        new_marks = int(input("Enter new marks : "))
        ref.data.marks = new_marks
        
    '''
         for(int i = 0 ; i < size - 1 ; i++)
                for(int j = 0 ; j < size - 1 - i ; j++)
             
    '''
    def ascSort(self):
        p = self.head
        while p.next != None:
            q = p.next
            while q != None:
                if p.data.marks > q.data.marks:
                    p.data, q.data = q.data, p.data
                q = q.next
            p = p.next

    def descSort(self):
        p = self.head
        while p.next != None:
            q = p.next
            while q != None:
                if p.data.marks < q.data.marks:
                    p.data, q.data = q.data, p.data
                q = q.next
            p = p.next

    def showList(self):
        q = self.head
        print(f'{"Roll":^15s}{"Name":^15s}{"Marks":^15s}')
        while q != None:
            print(f'{q.data.roll:^15d}{q.data.name:^15s}{q.data.marks:^15d}')
            q = q.next
            
if __name__ == '__main__':
    
    students_list = LinkedList()
    while True:
        print(f"\n\n{'Menu':^20s}")
        print('1.Add\n2.Delete\n3.Update\n4.Search\n5.Sort\n6.ShowList\n7.Exit')
        choice = int(input("Enter your choice : "))
        match choice:
            case 1:
                roll = int(input("Enter roll number : "))
                name = input("Enter name : ")
                marks = int(input("Enter marks : "))
                students_list.add(roll, name, marks)
            case 2:
                roll = int(input("Enter roll number of student to be deleted : "))
                ref = students_list.search(roll)
                if ref == None:
                    print(f'Record for roll : {roll} NOT FOUND!')
                else:
                    students_list.delete(ref)
            case 3:
                roll = int(input("Enter roll number of student to be updated : "))
                ref = students_list.search(roll)
                if ref == None:
                    print(f'Record for roll : {roll} NOT FOUND!')
                else:
                    students_list.update(ref)
            case 4:
                roll = int(input("Enter roll number of student to be searched : "))
                ref = students_list.search(roll)
                if ref == None:
                    print(f'Record for roll : {roll} NOT FOUND!')
                else:
                    print(f'{"Roll":^15s}{"Name":^15s}{"Marks":^15s}')
                    print(f'{ref.data.roll:^15d}{ref.data.name:^15s}{ref.data.marks:^15d}')
                    
            case 5:
                print("Enter 1 for Ascending 2 for Descending Sort : ")
                ch = int(input("Enter your choice : "))
                match ch:
                    case 1:
                        students_list.ascSort()
                    case 2:
                        students_list.descSort()
                print("Sorted!")
            case 6:
                students_list.showList()
            case 7:
                exit()