class Solution:
    def getWinner(self, arr: list[int], k: int) -> int:

        winner = arr[0]
        count = 0

        for challenger in arr[1:]:
            if winner > challenger:
                count += 1
            else:
                winner = challenger
                count = 1
            
            if count == k:
                    return winner
        
        return winner


        