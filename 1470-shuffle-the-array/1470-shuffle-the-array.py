class Solution(object):
    def shuffle(self, nums, n):

        ans = []
        a = n

        for i in range(n):
            ans.append(nums[i])
            ans.append(nums[a])
            a+=1

        return ans
