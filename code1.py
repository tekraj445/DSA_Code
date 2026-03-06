from math import gcd
from collections import defaultdict

def maxPoints(customer_locations):
    n = len(customer_locations)
    if n <= 2:
        return n

    result = 0

    for i in range(n):
        slope_count = defaultdict(int)
        same_point = 0
        max_slope_points = 0

        x1, y1 = customer_locations[i]

        for j in range(i + 1, n):
            x2, y2 = customer_locations[j]
            dx = x2 - x1
            dy = y2 - y1

            if dx == 0 and dy == 0:
                same_point += 1
            else:
                g = gcd(dx, dy)
                dx //= g
                dy //= g
                slope_count[(dx, dy)] += 1
                max_slope_points = max(max_slope_points, slope_count[(dx, dy)])

        result = max(result, max_slope_points + same_point + 1)

    return result

def main():
    # Example 1
    customer_locations = [[1, 1], [2, 2], [3, 3]]
    result1 = maxPoints(customer_locations)
    print("Maximum points on (Example 1):", result1)
    
    # Example 2
    customer_locations = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
    result2 = maxPoints(customer_locations)
    print("Maximum points on (Example 2):", result2)

if __name__ == "__main__":
    main()
