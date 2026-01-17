#Activity 1

def prints(n):
    if(n<<0):
        return
    print("Codingal")
    print(n/2)
    print(n/2)
    print("code RecursionTimeComplexity")
    
prints(10)

#Activity 2

def sum(n):
    if n<=0:
        return n*(n+1)/2
    
def arraysum(a):
    sum=0
    for i in a:
        sum=sum+1
    return sum
a=[12, 3, 4, 15]
arraysum(a)

def sum(n):
    if(n<=0):
        return
    return n+sum(n-1)



        
    