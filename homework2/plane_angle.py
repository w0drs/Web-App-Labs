import math


class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, no):
        return Point(self.x - no.x, self.y - no.y, self.z - no.z)

    def dot(self, no):
        return self.x * no.x + self.y * no.y + self.z * no.z

    def cross(self, no):
        return Point(
            self.y * no.z - self.z * no.y,
            self.z * no.x - self.x * no.z,
            self.x * no.y - self.y * no.x
        )

    def absolute(self):
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)


def plane_angle(a, b, c, d):
    """Вычисление угла между плоскостями ABC и BCD"""
    ab = b - a
    bc = b - c

    cb = c - b
    cd = c - d

    n1 = ab.cross(bc)
    n2 = cb.cross(cd)

    dot_product = n1.dot(n2)
    norm_product = n1.absolute() * n2.absolute()

    if norm_product < 1e-10:
        return 0.0

    cos_phi = dot_product / norm_product
    cos_phi = max(-1.0, min(1.0, cos_phi))

    angle_rad = math.acos(cos_phi)
    return math.degrees(angle_rad)