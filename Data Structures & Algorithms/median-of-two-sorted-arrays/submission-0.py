class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        i,j = 0,0
        med1 = 0,0
        len1,len2 = len(nums1), len(nums2)

        for count in range((len1+len2)//2 + 1):
            med2 = med1
            if i < len1 and j < len2:
                if nums1[i] > nums2[j]:
                    med1 = nums2[j]
                    j+=1
                else:
                    med1 = nums1[i]
                    i+=1
            elif i < len1:
                med1 = nums1[i]
                i+=1
            else:
                med1 = nums2[j]
                j+=1
        if (len2+len1) % 2:
            return float(med1)
        else:
            return (med1+med2)/ 2.0
