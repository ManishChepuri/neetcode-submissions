class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted([(p, s) for p, s in zip(position, speed)], key=lambda x: x[0], reverse=True)
        fleets = 0
        slowest = 0
        for pos, speed in cars:
            time = (target - pos) / speed

            if time > slowest:
                fleets += 1
                slowest = time
        
        return fleets



        