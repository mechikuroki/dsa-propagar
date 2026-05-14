from random import randint, choice

def propagar(array):
    l = array.copy()
    n = len(l)
    
    for i in range(n - 1):
        if l[i] == 1 and l[i+1] == 0:
            l[i+1] = 1
            
    for i in range(n - 1, 0, -1):
        if l[i] == 1 and l[i-1] == 0:
            l[i-1] = 1
            
    print(l)
    return

if __name__ == "__main__":
    mylist = [choice([-1, 0, 1]) for i in range(randint(1, 20))]
    print(mylist)
    propagar(mylist)
