import numpy as np
import torch

class BSP:
    def __init__(self, control_points, degree, knot_vector):
        self.control_points = torch.tensor(control_points, dtype=torch.float32)
        self.degree = degree
        self.knot_vector = torch.tensor(knot_vector, dtype=torch.float32)

    def basis_function(self, i, d, u):
        if d == 0:
            return torch.where((self.knot_vector[i] <= u) & (u < self.knot_vector[i + 1]), 1.0, 0.0)
        else:
            denom1 = self.knot_vector[i + d] - self.knot_vector[i]
            denom2 = self.knot_vector[i + d + 1] - self.knot_vector[i + 1]
            term1 = 0.0
            term2 = 0.0
            if denom1 > 0:
                term1 = (u - self.knot_vector[i]) / denom1 * self.basis_function(i, d - 1, u)
            if denom2 > 0:
                term2 = (self.knot_vector[i + d + 1] - u) / denom2 * self.basis_function(i + 1, d - 1, u)
            return term1 + term2

    def evaluate(self, u):
        n = len(self.control_points)
        d = self.degree
        point = torch.zeros(self.control_points.shape[1], dtype=torch.float32)
        for i in range(n):
            b = self.basis_function(i, d, u)
            point += b * self.control_points[i]
        return point