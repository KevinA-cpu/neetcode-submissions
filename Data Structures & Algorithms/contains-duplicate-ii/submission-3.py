class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashMap = {}
        for i in range(len(nums)):
            if nums[i] not in hashMap:
                hashMap[nums[i]] = {}
                hashMap[nums[i]][k+i] = i
            else:
                for j in hashMap[nums[i]]:
                    if i <= j:
                        return True
                else:
                    hashMap[nums[i]][k+i] = i   

        print(hashMap)     
        return False
