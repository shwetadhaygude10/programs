nums=[8,10,4,5,7]
target=12
def Two_Sum1(nums,target):
    seen=set()
    for num in nums:
        complement=target-num
        if complement in seen:
            return True
        seen.add(num)
    return False
print(Two_Sum1(nums,target))