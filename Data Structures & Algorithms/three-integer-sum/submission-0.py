class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for x in range(len(nums)):
            if x > 0 and nums[x] == nums[x-1]:
                continue

            second = x + 1
            third = len(nums) - 1
            
            while second < third:
                total = nums[x] + nums[second] + nums[third]

                if total > 0:
                    third -= 1
                elif total < 0:
                    second += 1
                else:
                    res.append([nums[x],nums[second],nums[third]])
                    second += 1

                    while nums[second] == nums[second-1] and second < third:
                        second += 1
        
        return res    