# Assuming the variables `mtx`, `dist`, `mtx_proj`, `dist_proj`, `rvecs_proj`, and `tvecs_proj`
# have already been initialized during calibration.

import cv2
import numpy as np

# Function to map camera pixels to projector pixels
import numpy as np
import cv2

def camera_to_projector_image(camera_img, mtx_cam, dist_cam, mtx_proj, dist_proj, rvec_proj, tvec_proj):
    h, w = camera_img.shape[:2]
    projector_img = np.zeros((h, w, 3), dtype=np.uint8)

    # Loop through each pixel in the camera image
    for y in range(h):
        for x in range(w):
            # Create a 3D point for the pixel (with a z-coordinate of 0)
            cam_point = np.array([[x, y, 0]], dtype=np.float32)
            cam_point_normalized, _ = cv2.projectPoints(cam_point, rvec_proj, tvec_proj, mtx_proj, dist_proj)

            proj_x, proj_y = int(cam_point_normalized[0][0][0]), int(cam_point_normalized[0][0][1])

            # Ensure the coordinates are within the projector image bounds
            if 0 <= proj_x < w and 0 <= proj_y < h:
                projector_img[proj_y, proj_x] = camera_img[y, x]

    return projector_img


    
