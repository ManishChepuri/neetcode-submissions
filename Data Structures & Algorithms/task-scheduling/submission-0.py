class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # queue for tasks on a cooldown
        # heap for tasks that are ready, sorted by frequency

        cooldown = deque() # (letter, startOfCooldown, frequency)
        readyTasks = [
            (-frequency, letter) for 
            letter, frequency in 
            Counter(tasks).items()
        ]
        heapq.heapify(readyTasks)

        cycles = 0
        while readyTasks or cooldown:
            if cooldown and cycles - cooldown[0][1] >= n:
                letter, _, frequency = cooldown.popleft()
                heapq.heappush(readyTasks, (-frequency, letter))

            cycles += 1
            if readyTasks:
                frequency, letter = heapq.heappop(readyTasks)
                frequency *= -1
                frequency -= 1
                if frequency > 0:
                    cooldown.append((letter, cycles, frequency))
            
        return cycles



            



