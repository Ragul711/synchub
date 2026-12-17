class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums2)
        max_dist = 0

        for i, val in enumerate(nums1):
            # Since we need i <= j < n, no later i can form a valid pair
            if i >= n:
                break

            left, right = i, n - 1
            best_j = -1

            while left <= right:
                mid = (left + right) // 2
                if nums2[mid] < val:
                    # Too small; discard mid and the entire right half
                    right = mid - 1
                else:
                    # Valid pair (mid >= i and nums2[mid] >= val);
                    # record mid and keep searching right for a larger j
                    best_j = mid
                    left = mid + 1

            if best_j != -1:
                max_dist = max(max_dist, best_j - i)

        return max_dist