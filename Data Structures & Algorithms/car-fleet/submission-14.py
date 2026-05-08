class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # ordered list of cars: [pos, spd]
        cars = sorted(list(map(list, zip(position, speed))))
        print(cars)
        i = len(cars) - 2
        slowest = (target - cars[-1][0]) / cars[-1][1]
        while i >= 0:
            arrivalTime = (target - cars[i][0]) / cars[i][1]
            print(f"({cars[i][0]}, {cars[i][1]})'s time: {arrivalTime}")
            print(f"slowest: {slowest}")
            if arrivalTime <= slowest:
                print(f"popping ({cars[i][0]}, {cars[i][1]})")
                cars.pop(i)
            else:
                slowest = arrivalTime
            i -= 1
        return len(cars)










