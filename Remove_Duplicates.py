ids=[25,8,13,25,4,20,8]


# print(set(ids))
def Remove_Duplicates(ids):
    seen=set()
    result=[]
    for cid in ids:
        if cid not in seen:
            seen.add(cid)
            result.append(cid)
    return result
print(Remove_Duplicates(ids))
    