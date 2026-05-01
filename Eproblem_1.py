#Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
import numpy as np
target = 6
nums = np.array([3,2,4])
rtype = np.array([0,0])
#print(nums)

#print(len(nums))
for x in range (len(nums)):
    z = nums[len(nums)-1]
    nums = nums[:-1]
    for i in range (len(nums)):
        if nums[i] + z == target:
            print(i,(len(nums)))
            

print(enumerate(nums))


#Key is to use hashmap because these can be instantly searched. 

#for i,num in 