class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        newNum=[]
        i = 0
        while(i<len(nums)):
            if i+1 < len(nums) and nums[i] != nums[i+1]:
                newNum.append(nums[i])
                i+=1
            else:
                i+=1

        if len(newNum) == 0 or nums[i-1] != newNum[-1]:
            newNum.append(nums[i-1])

        nums[:] = newNum
            
        return len(nums)