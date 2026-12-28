x=int(input(""))
for run in range(x):
    a=int(input(""))
    arr=[]

    for i in range(a):
        arr.append(int(input("")))
    answer=arr[0]
    for i in range(1,a):
        if answer <=arr[i]:
            answer=arr[i]-1
        # else :
        #     answer=answer
            
    print(answer)