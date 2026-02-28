for n in range(2,10):
    for i in range(2,n):
        if n%i==0:
            print(f"{n} equals {i}* {n//i} ")
            break


for i in range(2,19):
    if i%2==0:
        print("even number",i)
        continue
    print("odd number",i)
        
