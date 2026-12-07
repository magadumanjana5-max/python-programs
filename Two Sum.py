class Solution:
    def twoSum(self, nums, target):
        num_dict = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in num_dict:
                return [num_dict[complement], i]

            num_dict[nums[i]] = i


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    sol = Solution()
    output = sol.twoSum(nums, target)

    print("Input: nums =", nums, ", target =", target)
    print("Output:", output)
