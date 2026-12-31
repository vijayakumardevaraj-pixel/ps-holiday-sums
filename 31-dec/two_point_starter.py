# two point starter

a=[10,20,40,45,55,60,70]
target=90

def twopointstarter(a,target):
    st=0
    end=len(a) -1
    while st<=end:
        if a[st]+a[end] == target:
            return st, end
        elif a[st]+a[end] > target:
            end -=1
        else:
            st +=1
    return -1,-1

hl=twopointstarter(a,target)
print(hl)            