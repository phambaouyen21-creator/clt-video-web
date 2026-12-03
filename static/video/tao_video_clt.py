
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter

# 1. Thiet lap tham so mo phong
np.random.seed(42)

SO_LAN_LAY_MAU = 500
CAC_N = [1, 2, 5, 10, 30, 50]
SO_KHUNG = 100

# 2. Tao thu muc luu video
os.makedirs("static/video", exist_ok=True)

# 3. Tao du lieu tu phan phoi deu U(0, 1)
du_lieu = np.random.uniform(
    0, 1,
    (SO_LAN_LAY_MAU, max(CAC_N))
)

# 4. Tinh trung binh mau voi tung kich thuoc n
trung_binh_mau = {}

for n in CAC_N:
    trung_binh_mau[n] = np.mean(
        du_lieu[:, :n],
        axis=1
    )

# 5. Tao khung hinh mo phong
fig, ax = plt.subplots(figsize=(10, 6))


def cap_nhat(frame):
    ax.clear()

    # Xac dinh kich thuoc mau dang hien thi
    vi_tri = min(
        frame * len(CAC_N) // SO_KHUNG,
        len(CAC_N) - 1
    )

    n = CAC_N[vi_tri]
    gia_tri = trung_binh_mau[n]

    # Ve histogram cua trung binh mau
    counts, bins, patches = ax.hist(
        gia_tri,
        bins=25,
        density=True,
        alpha=0.7,
        color="skyblue",
        edgecolor="black",
        label="Histogram trung binh mau"
    )

    # 6. Tinh phan phoi chuan ly thuyet
    mu = 0.5
    sigma = np.sqrt(1 / (12 * n))

    x = np.linspace(0, 1, 500)

    y = (
        1 / (sigma * np.sqrt(2 * np.pi))
        * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    )

    # Ve duong cong chuan
    ax.plot(
        x,
        y,
        color="red",
        linewidth=2.5,
        label="Phan phoi chuan ly thuyet"
    )

    # 7. Cai dat tieu de va truc
    ax.set_title(
        f"Dinh li Gioi han Trung tam - n = {n}",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Gia tri trung binh mau", fontsize=11)
    ax.set_ylabel("Mat do", fontsize=11)

    ax.set_xlim(0, 1)

    # Tu dong dieu chinh chieu cao truc tung
    chieu_cao = max(
        float(np.max(counts)),
        float(np.max(y))
    )

    ax.set_ylim(0, chieu_cao * 1.15)

    # 8. Hien thi thong tin tren bieu do
    ax.text(
        0.05, 0.90,
        f"Kich thuoc mau n = {n}",
        transform=ax.transAxes,
        fontsize=12,
        bbox=dict(
            facecolor="white",
            alpha=0.8,
            edgecolor="gray"
        )
    )

    ax.legend(loc="upper right", fontsize=9)
    ax.grid(alpha=0.3)

    return []


# 9. Tao animation
animation = FuncAnimation(
    fig,
    cap_nhat,
    frames=SO_KHUNG,
    interval=100,
    repeat=True
)

# 10. Xuat video MP4
writer = FFMpegWriter(
    fps=10,
    bitrate=1800
)

duong_dan_video = "static/video/clt_simulation.mp4"

animation.save(
    duong_dan_video,
    writer=writer
)

plt.close(fig)

print("Da tao video CLT thanh cong!")
print("Duong dan:", duong_dan_video)
print("Kich thuoc mau:", CAC_N)
