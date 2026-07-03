# V1.1.0: Cleaning the code
import sensor

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_hmirror(True)
sensor.set_vflip(True)
sensor.skip_frames(time=2000)

# Thresholds LAB
thresholds = {
    "green": (22, 48, -36, -15, -6, 25),
    "yellow": (49, 65, -13, 8, 13, 31),
    "red": (17, 32, 17, 32, 8, 19),
    "black": (2, 11, -10, 2, -6, 4)
}

# votes used to set the ring color
votes = {
    "unknown": 0,
}

for color in thresholds:
    votes[color] = 0

# Circle radius separation (in percentage)
distances = [0.1, 0.3, 0.5, 0.7, 0.9]

# Cardinalities
directions = [
    (1, 0),   # Right
    (-1, 0),  # Left
    (0, 1),   # Top
    (0, -1),  # Bottom
]


def read_color(x, y):
    stats = img.get_statistics(roi=(x, y, 3, 3))  # Get LAB info 3x3 pixel
    L = stats.l_mean()
    A = stats.a_mean()
    B = stats.b_mean()

    for color_name, th in thresholds.items():
        if (th[0] <= L <= th[1] and
                th[2] <= A <= th[3] and
                th[4] <= B <= th[5]):
            return color_name
    return "unknown"


while True:
    img = sensor.snapshot()

    # Image center
    img_cx = img.width() // 2
    img_cy = img.height() // 2

    circles = img.find_circles(threshold=4500, r_min=50, r_max=95, x_margin=35, y_margin=35, r_margin=12)
    if circles:
        c = max(circles, key=lambda c: c.r())

        cx = c.x()
        cy = c.y()
        cr = c.r()
        img.draw_circle((cx, cy, cr), color=(255, 0, 0))
        img.draw_cross(cx, cy, color=(255, 255, 0))

        # For each ring
        for radius_ratio in distances:
            offset = int(cr * radius_ratio)  # Offset from the center of the circle to each ring

            for color in thresholds:
                votes[color] = 0

            votes["unknown"] = 0

            # Goes around the ring
            for dx, dy in directions:
                x = cx + (offset * dx)
                y = cy + (offset * dy)

                sample_color = read_color(x, y)  # Get color
                img.draw_circle(x, y, 3, color=(255, 0, 0))  # Drawing

                votes[sample_color] += 1
            winner = max(votes, key=votes.get)

            print(winner, end=" ")
        print()
