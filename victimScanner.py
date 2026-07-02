# V2: Identificação de cores, sistema de votação
import sensor

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_hmirror(True)
sensor.set_vflip(True)
sensor.skip_frames(time=2000)

green_th = (22, 48, -36, -15, -6, 25)
yellow_th = (49, 65, -13, 8, 13, 31)
red_th = (22, 34, 26, 36, 2, 21)
black_th = (2, 11, -10, 2, -6, 4)


def get_color(l_mean, a_mean, b_mean):
    if (green_th[0] <= l_mean <= green_th[1] and
            green_th[2] <= a_mean <= green_th[3] and
            green_th[4] <= b_mean <= green_th[5]):
        return "green"

    elif (yellow_th[0] <= l_mean <= yellow_th[1] and
            yellow_th[2] <= a_mean <= yellow_th[3] and
            yellow_th[4] <= b_mean <= yellow_th[5]):
        return "yellow"

    elif (red_th[0] <= l_mean <= red_th[1] and
            red_th[2] <= a_mean <= red_th[3] and
            red_th[4] <= b_mean <= red_th[5]):
        return "red"

    elif (black_th[0] <= l_mean <= black_th[1] and
            black_th[2] <= a_mean <= black_th[3] and
            black_th[4] <= b_mean <= black_th[5]):
        return "black"

    return "unknown"


while True:
    img = sensor.snapshot()

    # Centro da imagem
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

        distancias = [0.1, 0.3, 0.5, 0.7, 0.9]
        for d in distancias:
            deslocamento = int(cr * d)
            right = img.get_statistics(roi=(cx + deslocamento, cy, 3, 3))
            left = img.get_statistics(roi=(cx - deslocamento, cy, 3, 3))
            bottom = img.get_statistics(roi=(cx, cy + deslocamento, 3, 3))
            top = img.get_statistics(roi=(cx, cy - deslocamento, 3, 3))

            right_color = get_color(right.l_mean(), right.a_mean(), right.b_mean())
            left_color = get_color(left.l_mean(), left.a_mean(), left.b_mean())
            top_color = get_color(top.l_mean(), top.a_mean(), top.b_mean())
            bottom_color = get_color(bottom.l_mean(), bottom.a_mean(), bottom.b_mean())

            votes = {
                "green": 0,
                "yellow": 0,
                "red": 0,
                "black": 0,
                "unknown": 0,
            }

            for color in (right_color, left_color, top_color, bottom_color):
                votes[color] += 1

            winner = max(votes, key=votes.get)

            # Drawing
            img.draw_circle(cx + deslocamento, cy, 3, color=(255, 0, 0))
            img.draw_circle(cx - deslocamento, cy, 3, color=(255, 0, 0))
            img.draw_circle(cx, cy + deslocamento, 3, color=(255, 0, 0))
            img.draw_circle(cx, cy - deslocamento, 3, color=(255, 0, 0))

            print(winner, end=" ")
        print()
