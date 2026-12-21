class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        last = m + n
        while (m > 0 and n > 0):
            if nums1[m-1] > nums2[n-1]:
                nums1[last-1] = nums1[m-1]
                nums1[m-1] = 0
                print("nums1: ", nums1)
                print("nums2: ", nums2)
                m -= 1
                last -= 1
                print("m =: ", m)
                print("n =: ", n)
                print("last =: ", last)
            else:
                nums1[last-1] = nums2[n-1]
                nums2[n-1] = 0
                n -= 1
                last -= 1
                print("nums1: ", nums1)
                print("nums2: ", nums2)
                print("m =:", m)
                print("n =: ", n)
                print("last =: ", last)
            print("#---------#")
        while n > 0:
            nums1[n-1] = nums2[n-1]
            n -= 1
            last -= 1
            print("nums1: ", nums1)
            print("nums2: ", nums2)
            print("m =:", m)
            print("n =: ", n)
            print("last =: ", last)
        return 0
        