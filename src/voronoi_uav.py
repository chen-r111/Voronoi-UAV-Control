import numpy as np
import matplotlib.pyplot as plt

from scipy.spatial import Voronoi
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union


# 参数
AREA_SIZE=100

uav_points=np.array([
    [20,20],
    [80,20],
    [50,50],
    [20,80],
    [80,80]
])


COVER_RADIUS=25


# 后面继续放算法代码
