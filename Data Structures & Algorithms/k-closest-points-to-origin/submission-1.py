class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        dist_point = []
        for point in points:
            distance = math.sqrt(point[0]**2 + point[1]**2)
            heapq.heappush(dist_point, [distance, point])
        
        closest_points = []
        for i in range(k):
            add = heapq.heappop(dist_point)
            closest_points.append(add[1])
        return closest_points