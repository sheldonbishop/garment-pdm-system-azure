import numpy as np

class Kalman1D:
    def __init__(self, q=0.01, r=0.15, x0=0.0, p0=1.0):
        self.q = q
        self.r = r
        self.x = x0
        self.p = p0

    def update(self, y):
        self.p = self.p + self.q
        k = self.p / (self.p + self.r)
        residual = y - self.x
        self.x = self.x + k * residual
        self.p = (1 - k) * self.p
        z = residual / np.sqrt(self.p + self.r + 1e-8)
        return self.x, z