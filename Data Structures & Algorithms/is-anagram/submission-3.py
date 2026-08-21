class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arr1 = sorted(s)
        arr2 = sorted(t)

        if arr1 == arr2 and len(s) == len(t):
            return True
        else:
            return False