import math

def radius_sum(r1, r2):
    return r1+r2

def has_intersection(c1, c2):
    dx = c2["x"] - c1["x"]
    dy = c2["y"] - c1["y"]
    d=math.sqrt(dx**2 + dy**2)
    r_sum=c1["r"] + c2["r"]
    if d > r_sum:
        return {"intersects": False, "intersections_count": 0}
    elif d == r_sum:
        return {"intersects": True, "intersections_count": 1}
    else:
        return {"intersects": True, "intersections_count": 2}