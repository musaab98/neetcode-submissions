class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 1
        area = 0
        while r < len(height):
            print(f"l: {l} - r: {r}")
            if height[r] > height[r - 1]:
                # r >= l: fill everything to l then update r
                if height[r] >= height[l]:
                    h = height[l]
                    print(f"case a: {l}, {r}, {h}")
                    for i in range(r-1, l, -1):
                        area += h - height[i]
                        print(f"area: {area}")
                    l = r
                # r < l: fill until finding any wall taller than r
                else:
                    h = height[r]
                    print(f"case b: {l}, {r}, {h}")
                    for i in range(r-1, l, -1):
                        if height[i] < h:
                            area += h - height[i]
                            # update h[i] so it doesn't get refilled with water later
                            height[i] = h
                            print(f"area: {area}")
                        else:
                            break
            r += 1
        return area







