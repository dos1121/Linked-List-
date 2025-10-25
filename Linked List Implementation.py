# Assignment Linked List
class Node:
    def __init__ (self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__ (self):
        self.head = None
        self.tail = None

    def insert_at_beginning (self, data):
        new_node = Node (data)
        if self.head:
            new_node.next =self.head
            self.head = new_node
        else: 
            self.head = new_node
            self.tail = new_node
    
    def search (self, data):
        current_node = self.head 
        while current_node:
            if current_node.data == data:
                return True
            else:
                current_node = current_node.next
        return False
    
    def remove_at_beginning (self):
        if not self.head:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    def remove_at_end (self):
        if not self.head:
            return None
        if self.head == self.tail:
            removed_data = self.head.data
            self.head = None
            self.tail = None
            return removed_data
        
        current = self.head 
        while current.next != self.tail:
            current = current.next
        removed_data = self.tail.data
        current.next = None 
        self.tail = current
        return removed_data
    
    def remove_at (self,data):
        if not self.head:
            return None
        if self.head.data == data:
            return self. remove_at_beginning()
        
        current = self.head
        while current.next:
            if current.next.data == data:
                removed_data = current.next.data
                current.next = current.next.next
                if current.next is None:
                    self.tail = current
                return removed_data
            current = current.next
        return None
    
    def display (self):
        current = self.head
        while current:
            print (current.data, end= " --> ")
            current = current.next
        print("None")
        
ll = LinkedList()
ll.insert_at_beginning(10)
ll.insert_at_beginning(20)
ll.insert_at_beginning(30)
ll.display()  

print("Removed at beginning:", ll.remove_at_beginning())  
ll.display()  

print("Removed at end:", ll.remove_at_end()) 
ll.display() 

ll.insert_at_beginning(40)
ll.insert_at_beginning(50)
ll.display()  

print("Removed specific (40):", ll.remove_at(40))  
ll.display() 

print("Removed (not found):", ll.remove_at(999)) 



