class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        len1, len2 = len(nums1), len(nums2)
        l,r=0,len1-len2
        i = 0
        while(r < len1 and nums1[r] == 0):
            while(l < len1 and r!=l and nums2[i] > nums1[l]):
                l+=1
            
            if l == len1:
                break

            j=r
            k=j-1
            while(k>=l):
                temp = nums1[j]
                nums1[j] = nums1[k]
                nums1[k] = temp
                j-=1
                k-=1
            
            nums1[l] = nums2[i]
            i+=1
            r+=1



