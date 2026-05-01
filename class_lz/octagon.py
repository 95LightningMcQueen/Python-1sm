import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches


class Octagon:
    def __init__(self, side):
        self.side = side
        self.corner = 135
        self.k = 1 + math.sqrt(2)

    def area_and_perimeter(self):
        area = 2 * self.k * (self.side ** 2)
        perimeter = 8 * self.side
        return area, perimeter

    def circumscribed_circle(self):
        circumscribed_radius = self.side * math.sqrt(self.k/(self.k - 1))
        circumscribed_area = math.pi * (circumscribed_radius ** 2)
        return circumscribed_radius, circumscribed_area

    def entered_circle(self):
        entered_radius = self.side * self.k/2
        entered_area = math.pi * (entered_radius ** 2)
        return entered_radius, entered_area

    def draw(self):
        R, _ = self.circumscribed_circle()
        r, _ = self.entered_circle()
        figure, axes = plt.subplots()
        axes.set_aspect('equal')
        krug_vnesh = plt.Circle((0, 0), R, color='blue', fill=False, label='circumscribed', linestyle='--')
        axes.add_patch(krug_vnesh)
        krug_vnutr = plt.Circle((0, 0), r, color='red', fill=False, label='entered', linestyle='-.')
        axes.add_patch(krug_vnutr)
        points = []
        for i in range(8):
            ugol_rad = (math.pi / 4) * i + (math.pi / 8)
            x = R * math.cos(ugol_rad)
            y = R * math.sin(ugol_rad)
            points.append((x, y))
        figura_oct = patches.Polygon(points, closed=True, color='green', fill=False, linewidth=2, label='Octagon')
        axes.add_patch(figura_oct)
        granica = R * 1.2
        axes.set_xlim(-granica, granica)
        axes.set_ylim(-granica, granica)
        axes.grid(True)
        axes.legend()
        plt.show()
