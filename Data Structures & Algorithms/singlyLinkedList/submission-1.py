
class listNode:

    def __init__(self, val,nextNode=None):
        self.val = val
        self.next = nextNode

class LinkedList:
    
    def __init__(self):
        #Dummy Node
        self.head = listNode(-1)
        self.tail= self.head

    def get(self, index: int) -> int:
        cur = self.head.next
        cur_index=0
        while cur:
            if cur_index==index:
                return cur.val
            cur = cur.next
            cur_index+=1
        return -1 # Index out of bounds
    
    def insertHead(self, val: int) -> None:
        newNode = listNode(val)
        newNode.next=self.head.next
        self.head.next=newNode
        if not newNode.next:
            #if list was empty before inserting
            self.tail=newNode
        
    def insertTail(self, val: int) -> None:
        self.tail.next=listNode(val)
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        cur = self.head
        i=0
        while i< index and cur:
            i+=1
            cur = cur.next
        
        if cur and cur.next:
            if cur.next== self.tail:
                self.tail = cur
            cur.next= cur.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        cur = self.head.next
        res =[]
        while cur:
            res.append(cur.val)
            cur=cur.next
        return res
