class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        slowest = 0
        for p, s in sorted(list(zip(position, speed)), reverse=True):
            if (time := (target - p) / s) > slowest:
                fleets += 1
                slowest = time
        
        return fleets



        