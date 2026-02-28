#list as stkac
l=[3,5,6,7,7,3]
l.append(10)
l.append(12)
l.append(14)
l.append(30)
l.pop()

print(l)


#list as queue
list_name=["Karan","Rohi","Aman","Rishi"]
from collections  import deque

queue=deque(list_name)
queue.append("aman")
queue.append("rahul")
queue.popleft()

queue.popleft()

print(queue)
