
# Static-Voronoi-UAV-Control


## 项目简介

基于Voronoi划分的无人机静态区域封控算法。

实现：

- UAV空间部署
- 静态Voronoi区域划分
- 覆盖半径建模
- 封控覆盖率计算


## Environment

Python 3.10


## Requirements

numpy

scipy

shapely

matplotlib



## Run

进入src目录：

python voronoi_uav.py



## Result


输出：

- Voronoi区域划分图
- UAV覆盖率
- 封控结果可视化



## Algorithm

输入：

无人机位置：

P={p1,p2,...,pn}



输出：

Voronoi控制区域：

V1,V2,...,Vn



评价指标：

Coverage Rate
