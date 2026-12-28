a=int(input(""))
for i in range(a):
    formate=input("")
    j=len(formate)-1
    sln=0
    for i in range(len(formate)):
        if formate[len(formate)-1]=="L":
            print("-1")
            break
            
        else :
            if formate[j]=="S":
                sln+=((sln*2)+1)
            if formate[j]=="L":
                sln+=(sln-1)
        j-=1
    print(sln)