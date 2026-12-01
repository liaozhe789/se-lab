# -*- coding: utf-8 -*-
"""体系结构层次图：四层 + 每层组件，层间标注交互方式。"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

BLUE = "#2E6DA4"
DARK = "#1F4E79"
FILL_L = "#F4F9FD"
FILL_C = "#EAF3FB"
GREY = "#555555"

LAYERS = [
    # (y0, y1, 层名, 组件列表, 组件填充色)
    (80, 96, "表示层", ["引导界面", "登录界面", "监视老人状况", "控制机器人", "与老人交互", "系统设置"], FILL_C),
    (58, 74, "业务逻辑层",
     ["登录鉴权服务", "看护监控服务", "机器人控制服务", "视频语音服务", "定时提醒服务", "警报处置服务"], FILL_C),
    (36, 52, "数据访问层", ["用户数据访问", "设备数据访问", "监测记录访问", "警报数据访问"], FILL_C),
    (14, 30, "数据与设备层", ["业务数据库", "会话缓存", "设备网关"], "#F7F7F7"),
]

ARROWS = [
    (77, "HTTPS / JSON"),
    (55, "服务调用"),
    (33, "SQL / MQTT"),
]

fig, ax = plt.subplots(figsize=(12.0, 7.0), dpi=170)
ax.set_xlim(0, 100)
ax.set_ylim(11.5, 99)
ax.axis("off")

X0, X1 = 15.0, 98.5

for y0, y1, name, comps, fill in LAYERS:
    ax.add_patch(Rectangle((X0, y0), X1 - X0, y1 - y0, facecolor=FILL_L,
                           edgecolor=BLUE, lw=1.3, zorder=1))
    ax.add_patch(Rectangle((X0, y1 - 4.6), X1 - X0, 4.6, facecolor="#DCE9F5",
                           edgecolor=BLUE, lw=1.3, zorder=2))
    ax.text(X0 + 1.8, y1 - 2.3, name, ha="left", va="center", fontsize=11.5,
            color=DARK, fontweight="bold", zorder=3)

    n = len(comps)
    pad = 1.4
    gap = 1.6
    w = (X1 - X0 - 2 * pad - gap * (n - 1)) / n
    h = (y1 - y0 - 4.6) - 3.0
    by = y0 + 1.5
    for i, c in enumerate(comps):
        bx = X0 + pad + i * (w + gap)
        ax.add_patch(Rectangle((bx, by), w, h, facecolor=fill, edgecolor=BLUE,
                               lw=1.0, zorder=3))
        ax.text(bx + w / 2, by + h / 2, c, ha="center", va="center", fontsize=9.6,
                color="#1A1A1A", zorder=4, linespacing=1.3)

for y, label in ARROWS:
    for x in (32, 56, 80):
        ax.add_patch(FancyArrowPatch((x, y + 3.0), (x, y - 3.0),
                                     arrowstyle="-|>", mutation_scale=13,
                                     color=GREY, lw=1.1, zorder=5,
                                     shrinkA=0, shrinkB=0))
    ax.text(92.5, y, label, ha="right", va="center", fontsize=9.0, color=GREY,
            zorder=6, style="italic")

# 左侧竖向分层说明
ax.add_patch(Rectangle((2.0, 14), 9.5, 82, facecolor="#FFFFFF", edgecolor=BLUE,
                       lw=1.2, zorder=2))
ax.text(6.75, 55, "空巢老人\n看护软件\n分层体系", ha="center", va="center",
        fontsize=11.0, color=DARK, fontweight="bold", linespacing=1.6, zorder=3)

plt.tight_layout(pad=0.3)
out = "01_体系结构_层次图.png"
plt.savefig(out, bbox_inches="tight", facecolor="white")
print("saved", out)
