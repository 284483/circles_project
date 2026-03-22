import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from circles_project.circles_stats import has_intersection, radius_sum

# 2 prieniky
def test_two_intersections():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 1, "y": 0, "r": 2}
    result = has_intersection(c1, c2)
    assert result["intersections_count"] == 2

# 1 prienik
def test_one_intersection():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 4, "y": 0, "r": 2}
    result = has_intersection(c1, c2)
    assert result["intersections_count"] == 1

# rovnaké kružnice
def test_same_circle():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 0, "y": 0, "r": 2}
    result = has_intersection(c1, c2)
    assert result["intersects"] is True

# veľmi blízko (takmer dotyk)
def test_almost_touching():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 3.999, "y": 0, "r": 2}
    result = has_intersection(c1, c2)
    assert result["intersections_count"] == 2

# negatívny prípad
def test_no_intersection():
    c1 = {"x": 0, "y": 0, "r": 1}
    c2 = {"x": 10, "y": 10, "r": 1}
    result = has_intersection(c1, c2)
    assert result["intersections_count"] == 0

# test radius_sum
def test_radius_sum():
    assert radius_sum(2, 3) == 5