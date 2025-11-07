
class Linear_Probing(): # type: ignore
    def  __init__(self,size): # type: ignore
        self.size = size # type: ignore
        self.table = [None] * self.size
        self.delete = "Deleted"

    def Hashing(self,key): # type: ignore
        Return key % self.size # pyright: ignore

    def insert(self,key):  # type: ignore 
        index = self.Hashing(key) # type: ignore
        current_index = index
        while self.table[index] not in (None, self.delete):  # type: ignore
            if self.table[index] == key:   # type: ignore
                print(f"Key {key} already exist at index {index}")
                return
            index = (index + 1) % self.size
            
            if index == current_index:
                print("Hash Table is full")
                return

        self.table[index] = key
        def search(self,key):
            index = self.Hashing(key)
            original_index = index
            while self.table[index] is not None:
                if self.table[index] == key:
                    print(f"Key {key} found at index {index}")
                    return index
                index = (index + 1) % self.size
                if index == original_index:
                    print(f"Element Not Found")
                    break
            print(f"Key {key} is not Found ")
            return None  # Added return None if not found

    def delete(self,key):
        index = self.search(key)
        if index is not None and self.table[index] == key:  # Added index check
            self.table[index] = self.delete
            print(f"Element {key} is Deleted")

    def display(self):
        for i, key in enumerate(self.table):
            print(f"Key is {key} at index {i}")
     
    def menu(self):
        while True :
            print("Enter 1 to insert" )
            print("Enter 2 to Search")
            print("Enter 3 to delete")
            print("Enter 4 to display")
            print("Enter 5 to exit")

            option = int(input("Enter choice :"))
            
            if option == 1:
                self.insert(int(input("Enter key to insert :")))
            if option == 2:
                self.search(int(input("Enter key to search :")))
            if option == 3:
                self.delete(int(input("Enter key to delete :")))
            if option == 4:
                self.display()
            if option == 5:
                break

obj = Linear_Probing(10)
obj.menu()