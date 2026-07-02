# V1: Encontra e mapeia o círculo.
import sensor

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_hmirror(True)
sensor.set_vflip(True)
sensor.skip_frames(time=2000)

while True:
    img = sensor.snapshot()

    # Centro da imagem
    img_cx = img.width() // 2
    img_cy = img.height() // 2

    # pixels_threshold -> min pixel blob | merge -> join the blob separated
    circles = img.find_circles(threshold=4500, r_min=50, r_max=95, x_margin=35, y_margin=35, r_margin=12)
    if circles:
        c = max(circles, key=lambda c: c.r())
        # print(c)
        cx = c.x()
        cy = c.y()
        cr = c.r()
        img.draw_circle((cx, cy, cr), color=(255, 0, 0))
        img.draw_cross(cx, cy, color=(255, 255, 0))

        distancias = [0.1, 0.3, 0.5, 0.7, 0.9]
        for d in distancias:
            deslocamento = int(cr * d)
            img.draw_circle(cx + deslocamento, cy, 3, color=(255, 0, 0))
            img.draw_circle(cx - deslocamento, cy, 3, color=(255, 0, 0))
            img.draw_circle(cx, cy + deslocamento, 3, color=(255, 0, 0))
            img.draw_circle(cx, cy - deslocamento, 3, color=(255, 0, 0))
