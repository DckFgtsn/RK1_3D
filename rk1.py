import pygame
import math
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Заливка многоугольника")

traingle_points = [(120, 260), (200, 100), (280, 260)]
traingle2_points = [(112, 266), (200, 90), (288, 266)]


# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)


def draw_line(color, start_pos, end_pos):
    x1, y1 = start_pos
    x2, y2 = end_pos

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    while True:
        screen.set_at((x1, y1), color)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

def draw_dashed_line(color, start_pos, end_pos, dash_count):
    if dash_count <= 0:
        return
    x1, y1 = start_pos
    x2, y2 = end_pos
    dx = x2 - x1
    dy = y2 - y1

    for i in range(dash_count):
        t0 = i / dash_count
        t1 = (i + 1) / dash_count

        seg_start = (x1 + t0 * dx, y1 + t0 * dy)
        seg_end = (x1 + t1 * dx, y1 + t1 * dy)

        if i % 2 == 0:
            draw_line(color, (int(seg_start[0]), int(seg_start[1])),
                      (int(seg_end[0]), int(seg_end[1])))

def draw_circle(color, center, radius):
    x0, y0 = center  # Центр окружности

    # Инициализация переменных
    x = 0
    y = radius
    d = 3 - 2 * radius  # Параметр решения

    # Функция для отрисовки точек с учетом симметрии окружности
    def draw_circle_points(x, y):
        # Рисуем 8 симметричных точек
        screen.set_at((x0 + x, y0 + y), color)
        screen.set_at((x0 - x, y0 + y), color)
        screen.set_at((x0 + x, y0 - y), color)
        screen.set_at((x0 - x, y0 - y), color)
        screen.set_at((x0 + y, y0 + x), color)
        screen.set_at((x0 - y, y0 + x), color)
        screen.set_at((x0 + y, y0 - x), color)
        screen.set_at((x0 - y, y0 - x), color)

    # Основной цикл алгоритма
    while y >= x:
        # Рисуем точки текущего положения
        draw_circle_points(x, y)

        # Обновляем параметр решения и координаты
        if d > 0:
            y -= 1
            d = d + 4 * (x - y) + 10
        else:
            d = d + 4 * x + 6
        x += 1

def draw_circle_quarters(color, center, radius):
    x0, y0 = center  # Центр окружности

    # Инициализация переменных
    x = 0
    y = radius
    d = 1 - 2 * radius  # Начальное значение параметра решения

    # Функция для отрисовки точек с учетом симметрии четвертей
    def draw_symmetric_points(x, y):
        # Рисуем точки во всех четырех четвертях
        screen.set_at((x0 + x, y0 + y), color)  # Первая четверть (правый нижний)
        screen.set_at((x0 - x, y0 + y), color)  # Вторая четверть (левый нижний)
        screen.set_at((x0 - x, y0 - y), color)  # Третья четверть (левый верхний)
        screen.set_at((x0 + x, y0 - y), color)  # Четвертая четверть (правый верхний)

    # Рисуем начальные точки
    draw_symmetric_points(x, y)

    # Основной цикл алгоритма
    while y != 0:

        # Обновляем параметр решения
        if d < 0:
            x += 1
            d += 2 * x + 1
        elif d > 0:
            y -=1
            d += -2 * y +1
        else:
            x += 1
            y -= 1
            d += 2 * (x - y) + 2

        # Рисуем точки текущего положения
        draw_symmetric_points(x, y)

def draw_arc(color, center, radius, start_angle_deg, end_angle_deg, step=0.3):
    if radius <= 0:
        return

    x0, y0 = center

    start_rad = math.radians(start_angle_deg)
    end_rad   = math.radians(end_angle_deg)

    if end_rad < start_rad:
        end_rad += 2 * math.pi

    step_rad = math.radians(step)

    angle = start_rad
    while angle <= end_rad:
        x = int(x0 + radius * math.cos(angle))
        y = int(y0 + radius * math.sin(angle))
        screen.set_at((x, y), color)
        angle += step_rad

def draw_dashed_circle_by_angle(color, center, radius, draw_angle=30, skip_angle=30):
    if radius <= 0:
        return

    x0, y0 = center
    full_cycle = draw_angle + skip_angle
    total_steps = 360 + 1

    for i in range(total_steps):
        angle_deg = i
        angle_norm = angle_deg % 360
        remainder = angle_norm % full_cycle
        if remainder < draw_angle:
            rad = math.radians(angle_deg)
            x = int(x0 + radius * math.cos(rad))
            y = int(y0 + radius * math.sin(rad))
            screen.set_at((x, y), color)

def fill_circle(color, center, radius):
    if radius <= 0:
        return

    x0, y0 = center
    r2 = radius * radius
    for y in range(y0 - radius, y0 + radius + 1):
        dy = y - y0
        dy2 = dy * dy
        if dy2 > r2:
            continue

        dx = int(math.sqrt(r2 - dy2))

        x_start = x0 - dx
        x_end = x0 + dx
        for x in range(x_start, x_end + 1):
            screen.set_at((x, y), color)

def find_intersections(points, scanline_y):
    intersections = []
    n = len(points)

    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]

        if y1 == y2:
            continue

        if (y1 <= scanline_y < y2) or (y2 <= scanline_y < y1):
            t = (scanline_y - y1) / (y2 - y1)
            x_intersect = x1 + t * (x2 - x1)
            intersections.append(x_intersect)

    intersections.sort()
    return intersections

def fill_polygon_scanline(color, points):
    min_y = min(y for x, y in points)
    max_y = max(y for x, y in points)

    for y in range(int(min_y), int(max_y) + 1):
        intersections = find_intersections(points, y)

        for i in range(0, len(intersections), 2):
            if i + 1 < len(intersections):
                start_x = int(intersections[i])
                end_x = int(intersections[i + 1])

                for x in range(start_x, end_x + 1):
                    screen.set_at((x, y), color)

def barycentric_coords(p, a, b, c):
    x, y = p
    x1, y1 = a
    x2, y2 = b
    x3, y3 = c

    denom = (y2 - y3)*(x1 - x3) + (x3 - x2)*(y1 - y3)
    if abs(denom) < 1e-10:
        return -1, -1, -1

    u = ((y2 - y3)*(x - x3) + (x3 - x2)*(y - y3)) / denom
    v = ((y3 - y1)*(x - x3) + (x1 - x3)*(y - y3)) / denom
    w = 1 - u - v

    return u, v, w

def draw_textured_triangle_manual(screen, image, tri):
    a, b, c = tri

    min_x = max(0, int(min(a[0], b[0], c[0])))
    max_x = min(screen.get_width() - 1, int(max(a[0], b[0], c[0])))
    min_y = max(0, int(min(a[1], b[1], c[1])))
    max_y = min(screen.get_height() - 1, int(max(a[1], b[1], c[1])))

    img_width, img_height = image.get_size()

    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            u, v, w = barycentric_coords((x, y), a, b, c)
            if u >= 0 and v >= 0 and w >= 0:
                u_img = v
                v_img = w

                img_x = int(u_img * (img_width - 1))
                img_y = int(v_img * (img_height - 1))

                img_x = max(0, min(img_width - 1, img_x))
                img_y = max(0, min(img_height - 1, img_y))

                color = image.get_at((img_x, img_y))
                screen.set_at((x, y), color)

def bezier_3point(t, p0, p1, p2):
    x = (1 - t)**2 * p0[0] + 2 * (1 - t) * t * p1[0] + t**2 * p2[0]
    y = (1 - t)**2 * p0[1] + 2 * (1 - t) * t * p1[1] + t**2 * p2[1]
    return x, y

def draw_bezier_3curve(color, points, step=0.001):
    p0, p1, p2 = points
    t = 0.0
    while t <= 1.0:
        x, y = bezier_3point(t, p0, p1, p2)
        screen.set_at((int(x), int(y)), color)
        t += step

def bezier_4point(t, points):
    p0, p1, p2, p3 = points

    x = (1 - t)**3 * p0[0] + 3 * (1 - t)**2 * t * p1[0] + 3 * (1 - t) * t**2 * p2[0] + t**3 * p3[0]
    y = (1 - t)**3 * p0[1] + 3 * (1 - t)**2 * t * p1[1] + 3 * (1 - t) * t**2 * p2[1] + t**3 * p3[1]
    return x, y

def draw_bezier_4curve(color, points, step=0.001):
    t = 0.0
    while t <= 1.0:
        x, y = bezier_4point(t, points)
        screen.set_at((int(x), int(y)), color)
        t += step

def point_line_distance(px, py, x1, y1, x2, y2):
    # Вектор отрезка
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(px - x1, py - y1)
    # Параметр проекции
    t = ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)
    t = max(0, min(1, t))
    proj_x = x1 + t * dx
    proj_y = y1 + t * dy
    return math.hypot(px - proj_x, py - proj_y)

def bezier3_point(t, p0, p1, p2):
    u = 1 - t
    x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]
    y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
    return x, y

def bezier4_point(t, p0, p1, p2, p3):
    u = 1 - t
    x = (u**3)*p0[0] + 3*(u**2)*t*p1[0] + 3*u*(t**2)*p2[0] + (t**3)*p3[0]
    y = (u**3)*p0[1] + 3*(u**2)*t*p1[1] + 3*u*(t**2)*p2[1] + (t**3)*p3[1]
    return x, y

def draw_bezier3_adaptive(color, p0, p1, p2, tolerance):
    def recurse(t0, t1, p_start, p_end):
        t_mid = (t0 + t1) / 2
        p_mid = bezier3_point(t_mid, p0, p1, p2)
        #draw_line(BLACK,p_start,p_mid)
        #draw_line(BLACK, p_end, p_mid)
        dist = point_line_distance(p_mid[0], p_mid[1], p_start[0], p_start[1], p_end[0], p_end[1])
        #print(dist)
        if dist <= tolerance:
            #print("drawed")
            draw_line(color, p_start, p_end)
        else:
            #print("deeppen")
            recurse(t0, t_mid, p_start, p_mid)
            recurse(t_mid, t1, p_mid, p_end)

    start = bezier3_point(0.0, p0, p1, p2)
    end = bezier3_point(1.0, p0, p1, p2)
    recurse(0.0, 1.0, start, end)

def draw_bezier4_adaptive(color, p0, p1, p2, p3, tolerance):
    def recurse(t0, t1, p_start, p_end):
        t_mid = (t0 + t1) / 2
        p_mid = bezier4_point(t_mid, p0, p1, p2, p3)
        dist = point_line_distance(p_mid[0], p_mid[1], p_start[0], p_start[1], p_end[0], p_end[1])
        if dist <= tolerance:
            draw_line(color, p_start, p_end)
        else:
            recurse(t0, t_mid, p_start, p_mid)
            recurse(t_mid, t1, p_mid, p_end)

    start = bezier4_point(0.0, p0, p1, p2, p3)
    end = bezier4_point(1.0, p0, p1, p2, p3)
    recurse(0.0, 1.0, start, end)


my_image = pygame.image.load("headTeacher_Sergey.jpg").convert_alpha()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    draw_line(BLACK, (0, 13), (400, 220))

    draw_textured_triangle_manual(screen, my_image, traingle_points)

    draw_arc(BLACK, (200, 200), 180, 0, 225)

    #fill_polygon_scanline(GREEN, traingle_points)

    for i in range(len(traingle_points)):#обычный
        draw_line(BLACK, traingle_points[i], traingle_points[(i + 1) % len(traingle_points)])
        pass

    for i in range(len(traingle2_points)):# пунктирный
        draw_dashed_line(BLACK, traingle2_points[i], traingle2_points[(i + 1) % len(traingle2_points)], 11)

    fill_circle(WHITE, (200, 200), 40)
    draw_circle(BLACK, (200, 200), 40)
    draw_dashed_circle_by_angle(BLACK, (200, 200), 34)


    pygame.display.flip()
"""
    fill_polygon_scanline(GREEN, points)

    for i in range(len(points)):
        draw_line(BLACK, points[i], points[(i + 1) % len(points)])
"""


pygame.quit()
sys.exit()
