class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []

        for i in range(len(position)):
            cars.append((position[i], speed[i]))
        
        res = 0
        cars.sort(key=lambda x:x[0], reverse=True)
        time_need = float("-inf")

        for pos, spd in cars:
            time = (target - pos) / spd
            if time > time_need:
                res += 1
                time_need = time
        
        return res