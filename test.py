import numpy as np
import matplotlib.pyplot as plt

# Assuming the pattern size and center distance are predefined
patternSize = (4, 13)  # (columns, rows)
centerDistance = 27  # distance between centers

# Array to hold the grid points
objp = np.zeros((patternSize[1] * patternSize[0], 3), np.float32)

# Generating object points for an asymmetric circle grid
for i in range(patternSize[1]):  # Rows
    for j in range(patternSize[0]):  # Columns
        if i % 2 == 0:
            # Even rows: points are aligned vertically
            x = j * centerDistance
            y = i * centerDistance / 2
        else:
            # Odd rows: points are staggered
            x = j * centerDistance + centerDistance / 2
            y = i * centerDistance / 2
        objp[i * patternSize[0] + j] = [x, y, 0]

# Extracting x and y coordinates
x_points = objp[:, 0]
y_points = objp[:, 1]

# Plotting the points
plt.figure(figsize=(8, 6))
plt.scatter(x_points, y_points, c='r', marker='o')  # 'r' for red color, 'o' for circle marker
plt.title('Asymmetric Circle Grid')
plt.xlabel('X coordinate')
plt.ylabel('Y coordinate')
plt.grid(True)
plt.axis('equal')  # Ensures that one unit in x is of the same length as in y
plt.show()
