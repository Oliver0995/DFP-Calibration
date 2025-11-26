import os
import sys
import numpy as np
import cv2
from matplotlib import pyplot as plt
import csv


def init_calibration(patternSize, centerDistance):
    

    # Create blob detector with specific parameters
    blobParams = cv2.SimpleBlobDetector_Params()
    blobParams.maxArea = 100000  # max area of a blob
    blobParams.blobColor = 255   # looking for white blobs
    blobDetector = cv2.SimpleBlobDetector_create(blobParams)
            
    # Calibration flags
    flags = cv2.CALIB_CB_ASYMMETRIC_GRID | cv2.CALIB_CB_CLUSTERING
    flags2 = cv2.CALIB_FIX_K3 | cv2.CALIB_RATIONAL_MODEL


    objp = np.zeros((patternSize[1] * patternSize[0], 3), np.float32)

    # Generating object points for an asymmetric circle grid
    for i in range(patternSize[1]):  # Rows
        for j in range(patternSize[0]):  # Columns
            # Check if the row is even or odd
            if i % 2 == 0:
                # Even rows are directly aligned vertically
                x = j * centerDistance
                y = i * centerDistance / 2
            else:
                # Odd rows are staggered
                x = j * centerDistance + centerDistance / 2
                y = i * centerDistance / 2
            objp[i * patternSize[0] + j] = [x, y, 0]

        
    return objp, blobDetector, flags, flags2


def finalise_calibration(objpoints, imgpoints, image_size, flags2, output_folder):
    if len(objpoints) > 0:
        ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, image_size, None, None, flags=flags2)

        mean_errors = []
        for i in range(len(objpoints)):
            imgpoints2, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], mtx, dist)
            error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2) / len(imgpoints2)
            mean_errors.append(error)
        mean_error = np.mean(mean_errors)
        
        rms_error = np.sqrt(mean_error)
        rms_file_path = os.path.join(output_folder, 'CAM_RMS_error.txt')
        with open(rms_file_path, 'w') as f:
            f.write(f"RMS Error: {rms_error}")
        
        camera_matrix_path = os.path.join(output_folder, 'CAM_intrinsic.csv')
        distortion_coefficients_path = os.path.join(output_folder, 'CAM_distortion_coefficients.csv')
        np.savetxt(camera_matrix_path, mtx, delimiter=',')
        np.savetxt(distortion_coefficients_path, dist, delimiter=',')

        R_cam, _ = cv2.Rodrigues(rvecs[0])
        extrinsic_matrix_cam = np.hstack((R_cam, tvecs[0]))
        extrinsics_path = os.path.join(output_folder, 'CAM_extrinsic_matrix.csv')
        np.savetxt(extrinsics_path, extrinsic_matrix_cam, delimiter=',')

        print(f"Camera matrix saved to: {camera_matrix_path}")
        print(f"Distortion coefficients saved to: {distortion_coefficients_path}")
        print(f"RMS Error saved to: {rms_file_path}")
        print(f"Extrinsic matrix saved to: {extrinsics_path}")

        return mtx, dist, rvecs, tvecs, rms_error, mean_errors
    else:
        print("No object points collected for calibration.")
        return None, None, None, None, None,  []



import numpy as np
import cv2
import os
import csv

def finalise_projector_calibration(objpoints, projector_points, image_size, flags2, output_folder):
    if len(objpoints) > 0:
        # Calibrate the projector using the established correspondences
        ret, mtx_proj, dist_proj, rvecs_proj, tvecs_proj = cv2.calibrateCamera(objpoints, projector_points, image_size, None, None, flags=flags2)

        mean_errors = []
        for i in range(len(objpoints)):
            proj_points2, _ = cv2.projectPoints(objpoints[i], rvecs_proj[i], tvecs_proj[i], mtx_proj, dist_proj)
            error = cv2.norm(projector_points[i].reshape(-1, 1, 2), proj_points2, cv2.NORM_L2) / len(proj_points2)
            mean_errors.append(error)
        mean_error = np.mean(mean_errors)

        rms_error = np.sqrt(mean_error)
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        rms_file_path = os.path.join(output_folder, 'PROJ_RMS_error.txt')
        with open(rms_file_path, 'w') as f:
            f.write(f"RMS Error: {rms_error}\n")

        projector_matrix_path = os.path.join(output_folder, 'PROJ_intrinsic.csv')
        distortion_coefficients_path = os.path.join(output_folder, 'PROJ_distortion_coefficients.csv')
        np.savetxt(projector_matrix_path, mtx_proj, delimiter=',')
        np.savetxt(distortion_coefficients_path, dist_proj, delimiter=',')

        # Save the 3x4 extrinsic matrix of the first location
        R_proj, _ = cv2.Rodrigues(rvecs_proj[0])
        extrinsic_matrix_proj = np.hstack((R_proj, tvecs_proj[0]))
        extrinsics_path = os.path.join(output_folder, 'PROJ_extrinsic_matrix.csv')
        np.savetxt(extrinsics_path, extrinsic_matrix_proj, delimiter=',')

        print(f"Projector matrix saved to: {projector_matrix_path}")
        print(f"Distortion coefficients saved to: {distortion_coefficients_path}")
        print(f"RMS Error saved to: {rms_file_path}")
        print(f"Extrinsic matrix saved to: {extrinsics_path}")

        return mtx_proj, dist_proj, rvecs_proj, tvecs_proj, rms_error, mean_errors
    else:
        print("No object points collected for calibration.")
        return None, None, None, None, None, []
