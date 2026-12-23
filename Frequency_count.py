list=['home','cart','blog','home','cart']
count={}
def Frequency_count(list):
    for page in list:
        if page in count:
            count[page]+=1
        else:
            count[page]=1
    print(count)


Frequency_count(list)

