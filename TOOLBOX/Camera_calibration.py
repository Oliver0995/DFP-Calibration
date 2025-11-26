import numpy as np
import cv2
import os

def detect_circle_grid(image_path, patternSize):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"Failed to load image at {image_path}")
        return None, False

    blobParams = cv2.SimpleBlobDetector_Params()
    blobParams.maxArea = 100000  # max area of a blob
    blobParams.blobColor = 255   # looking for white blobs
    blobDetector = cv2.SimpleBlobDetector_create(blobParams)

    flags = cv2.CALIB_CB_ASYMMETRIC_GRID | cv2.CALIB_CB_CLUSTERING
    found, centers = cv2.findCirclesGrid(img, patternSize, blobDetector=blobDetector, flags=flags)
    if found:
        img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        cv2.drawChessboardCorners(img_color, patternSize, centers, found)
        return img_color
    else:
        print(f"Grid not found in image: {image_path}")
        return None
    
def save_calibration_image(image, filename, base_path):
    if image is None:
        print("No image to save.")
        return

    output_path = os.path.join(base_path, filename)
    cv2.imwrite(output_path, image)
    print(f"Image saved to {output_path}")


def generate_circle_grid_points(patternSize, centerDistance):
    numPoints = patternSize[0] * patternSize[1]
    worldPoints = np.zeros((numPoints, 3))  # 3D points with zero Z-coordinate
    idx = 0
    for i in range(patternSize[1]):
        for j in range(patternSize[0]):
            worldPoints[idx, :2] = [j * centerDistance, i * centerDistance]
            idx += 1
    return worldPoints

def calibrate_camera(image_points, world_points, image_size):
    # Ensure the points are in the correct format as a list of lists and type float32
    world_points = np.array(world_points, dtype=np.float32).reshape(-1, 1, 3)
    image_points = np.array(image_points, dtype=np.float32).reshape(-1, 1, 2)

    # Calibrate the camera
    ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera([world_points], [image_points], image_size, None, None)
    return mtx, dist, rvecs, tvecs


import numpy as np
import cv2

def generate_world_points(pattern_dims, center_distance, pattern_type="asymmetric"):
    """Generates world coordinates for the asymmetric circle grid."""
    points = []
    for i in range(pattern_dims[1]):  # pattern_dims[1] corresponds to number of rows (y direction)
        for j in range(pattern_dims[0]):  # pattern_dims[0] corresponds to number of columns (x direction)
            point = [j * center_distance, i * center_distance, 0]
            if i % 2 == 1:
                point[0] += center_distance / 2
            points.append(point)
    return np.array(points, dtype=np.float32)