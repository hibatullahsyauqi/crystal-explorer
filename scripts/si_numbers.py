import numpy as np
a = 5.431 # Silicon lattice constant in Angstroms

def fcc_vectors(a):
    return np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * a / 2

A = fcc_vectors(a)

def fcc_volume(A): # angstroms cubed
    return abs(np.dot(A[0], np.cross(A[1], A[2])))

def fcc_atoms_per_nanometer_cubed(A):
    return 2 * 1000 / fcc_volume(A)

def fcc_nearest_neighbor_distance(a):
    return np.sqrt(3) * a / 4

print(f"Volume: {fcc_volume(A):.3f} Å³; Atoms per nm³: {fcc_atoms_per_nanometer_cubed(A):.3f}; Nearest neighbor distance: {fcc_nearest_neighbor_distance(a):.3f} Å")

assert abs(fcc_volume(A) - a**3 / 4) < 1e-9, "Volume calculation is incorrect"

assert abs(fcc_atoms_per_nanometer_cubed(A) - 8 / a**3 * 1000) < 1e-9, "Density is wrong"