import os
import sys
import numpy as np
import cv2
from matplotlib import pyplot as plt
import pickle  
from TOOLBOX.Multi_frequency_unwrap import multi_frequency_unwrap
from TOOLBOX import screen_size, white_image
from TOOLBOX.visualisation import visualise_phase_map
from TOOLBOX.CALIBRATION import init_calibration, finalise_calibration, finalise_projector_calibration
from TOOLBOX.projector_image import camera_to_projector_image



###  Set up parameters  ###

# Existing data was obtained using DLP LightCrafter 4500 projector with raw resolution 1140(height)*912(width) which is screen_size(device) is commented out. 
device = 1 # Connected device. set to 1 for projector and 0 for screen of laptop
# width, height = screen_size(device) 
height = 1140 
width = 912
Res = [height, width]
dev_orien = 1  # Orientation of camera and projector set up; 0 for vertical, 1 for horizontal 

###  Fringe analysis parameters  ###

unwrap = 'hierarchical'  # Unwrapping method
Period = 18  # Fringe period for the highest frequency fringe
Phase_num = 9  # Number of phase shifts for the high frequency fringe
Phase_num_2 = 6  # Number of phase shifts for the lower frequencies
Phase_map_hor = {} # Dictionaries for horizontal phase maps
Phase_map_ver = {} # Dictionaries for vertical phase maps

### calibration parameters ###

pos_num = 4  # Number of positions of the dot grid you want to capture
patternSize = (4,13) # Size of the dot grid in terms of circles in rows and columns
centerDistance = 27 # Adjacent distance between the centers of the circles
image_locations = [] # List of White image locations to be processed for calibration
#objpoints = [] # Array to store object points
#imgpoints = [] # Array to store image points from all images.
#image_size = [None]  # Initialize image size # This is calculated in the code # for this experiment camera size is [3648, 5472]
#imageSize_proj = [height, width] # Size of the projector image
#successful_images = []  # List to keep track of successful detections
#params = {} # Dictionary to store calibration parameters




# Directory setup

filename = 'Calibration'
base_path = os.path.join(os.getcwd(), filename) # Main directory 'Calibration'
os.makedirs(base_path, exist_ok=True)

white_images_path = os.path.join(base_path, 'white images') # Directory for storing white images
os.makedirs(white_images_path, exist_ok=True)  

Cam_folder = os.path.join(base_path, 'Camera calibration') # Directory for storing camera calibration results and images
os.makedirs(Cam_folder, exist_ok=True)

visualisation_folder = os.path.join(base_path, 'visualisations') # Directory for saving visualizations
os.makedirs(visualisation_folder, exist_ok=True)

Proj_folder = os.path.join(base_path, 'Projector calibration') # Directory for storing camera calibration results and images
os.makedirs(Proj_folder, exist_ok=True)

# There is another directory for the captured images for horizontal and vertical fringes for each pos_num



# Processing each position
for k in range(pos_num):
    print(f"Position {k+1} - Align and stabilize the setup, then press enter to capture.")
    input("Press Enter to continue...")

    # Directory paths for saving the results
    hor_path = os.path.join(base_path, "horizontal", f"pos_{k+1}")
    ver_path = os.path.join(base_path, "vertical", f"pos_{k+1}")
    os.makedirs(hor_path, exist_ok=True)
    os.makedirs(ver_path, exist_ok=True)

    # Multi-frequency unwrapping
    Phase_map_hor[k] = multi_frequency_unwrap(hor_path, device, Period, Phase_num, 1, unwrap, Res, Phase_num_2)
    Phase_map_ver[k] = multi_frequency_unwrap(ver_path, device, Period, Phase_num, 0, unwrap, Res, Phase_num_2)

    white_image_filename = os.path.join(white_images_path, f'Img_{k+1}.bmp')
    
    # Check if the white image file exists
    if not os.path.exists(white_image_filename):
        print(f"White image not found at {white_image_filename}") #if time replace this with capture white images
    else:
        print(f"Found white image at {white_image_filename}")
        image_locations.append(white_image_filename)


# Visualize and save each horizontal and vertical phase map
for k in range(pos_num):
    visualise_phase_map(Phase_map_hor[k], f'Hor_Phase_map_Pos_num {k+1}', visualisation_folder)
    visualise_phase_map(Phase_map_ver[k], f'Ver_phase_map_Pos_num {k+1}', visualisation_folder)

#np.save(os.path.join(base_path, 'Phase_map_hor.npy'), Phase_map_hor)  # Saves the dictionary as a .npy file
#np.save(os.path.join(base_path, 'Phase_map_ver.npy'), Phase_map_ver)



########################################################
######            CAMERA CALIBRATION              ######    
########################################################

params = {}


# The parameters for this are found at the start of the script

objp, blobDetector, flags, flags2 = init_calibration(patternSize, centerDistance)

successful_images = []  # List to keep track of successful detections
projector_points = []
#pos_num = 4  # Number of positions of the dot grid you want to capture
patternSize = (4,13) # Size of the dot grid in terms of circles in rows and columns
centerDistance = 27 # Adjacent distance between the centers of the circles
objpoints = [] # Array to store object points
imgpoints = [] # Array to store image points from all images.
image_size = [None] 

for i, location in enumerate(image_locations):
    print(f"Processing {location}")
    img = cv2.imread(location, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"Failed to load image {location}")
        continue
    if image_size[0] is None:
        image_size[0] = img.shape[::-1]  # Get the image size from the first successful read

    img = cv2.equalizeHist(img)  # Enhance contrast for better grid detection
    ret, centers = cv2.findCirclesGrid(img, patternSize, None, blobDetector=blobDetector, flags=flags)
    if ret:
        objpoints.append(objp)
        imgpoints.append(centers)
        successful_images.append(i)  # Track successful detections by index
        img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        cv2.drawChessboardCorners(img_color, patternSize, centers, ret)
        cv2.imwrite(os.path.join(Cam_folder, f'Processed_Img_{os.path.basename(location)}.bmp'), img_color)

import matplotlib.pyplot as plt

if objpoints:
    mtx, dist, rvecs_cam, tvecs_cam, rms_error, mean_errors = finalise_calibration(
        objpoints, imgpoints, image_size[0], flags2, Cam_folder
    )

    x_positions = range(1, len(mean_errors) + 1)
    overall_mean_error = np.mean(mean_errors)
    
    plt.figure(figsize=(10, 6))
    plt.bar(x_positions, mean_errors, color='blue', label='Mean Reprojection Error per Image')
    plt.axhline(y=overall_mean_error, color='green', linestyle='--', linewidth=2, label=f'Overall Mean Error: {overall_mean_error:.2f} pixels')
    plt.axhline(y=rms_error, color='red', linestyle='-', linewidth=2, label=f'RMS Error: {rms_error:.2f} pixels')
    plt.xlabel('White Image Location')
    plt.ylabel('Reprojection Error (pixels)')
    plt.title('Reprojection Error per Image')
    plt.xticks(x_positions)
    plt.legend()
    plt.tight_layout()
    graph_CAM = os.path.join(Cam_folder, 'Projector_Reprojection_Error.png')
    plt.savefig(graph_CAM)


    # Get the extrinsic parameters for the first location
    first_rvec_cam = rvecs_cam[0]
    first_tvec_cam = tvecs_cam[0]

    # Convert the first rotation vector to a rotation matrix
    R_cam, _ = cv2.Rodrigues(first_rvec_cam)

    # Form the 3x4 extrinsic matrix
    extrinsic_matrix_cam = np.hstack((R_cam, first_tvec_cam))

    params['CameraParameters1'] = {
        'mtx': mtx, 
        'dist': dist, 
        'extrinsic_matrix': extrinsic_matrix_cam  # Store the 3x4 matrix directly
    }

    print("Camera calibration completed and saved. Extrinsics saved for the first location as a 3x4 matrix.")




for i in successful_images[:4]:  # Adjust the number of images as needed
    img_pts = imgpoints[i]
    cur_H = Phase_map_hor[i]
    cur_V = Phase_map_ver[i]
    img_color_proj = np.ones((height, width, 3), dtype=np.uint8) * 255

    proj_pts = []
    for pt in img_pts:
        u, v = pt.ravel()

        # Calculate absolute phase
        absolute_phase_h = cur_H[int(v), int(u)]
        absolute_phase_v = cur_V[int(v), int(u)]

        # Apply formula to convert absolute phase to projector coordinates
        j_proj = (absolute_phase_h * Period) / (2 * np.pi)*2
        i_proj = (absolute_phase_v * Period) / (2 * np.pi)

        proj_pts.append([i_proj, j_proj])

    proj_pts = np.array(proj_pts, dtype=np.float32)

    # Convert to required format for cv2.drawChessboardCorners
    proj_pts = proj_pts.reshape(-1, 1, 2)

    # Define the pattern size, adjust according to your grid

    cv2.drawChessboardCorners(img_color_proj, patternSize, proj_pts, True)

    # Append the processed points to projector_points
    projector_points.append(proj_pts)

    # Save the image with the drawn grid
    cv2.imwrite(os.path.join(Proj_folder, f'Projected_Grid_{i}.bmp'), img_color_proj)



imageSize_proj = [height, width*2]

if objpoints:
    mtx_proj, dist_proj, rvecs_proj, tvecs_proj, rms_error_proj, mean_errors_proj = finalise_projector_calibration(
        objpoints[:4], projector_points, imageSize_proj, flags2, Proj_folder, None
    )

    x_positions = range(1, len(mean_errors_proj) + 1)
    overall_mean_error_proj = np.mean(mean_errors_proj)
    
    plt.figure(figsize=(10, 6))
    plt.bar(x_positions, mean_errors_proj, color='blue', label='Mean Reprojection Error Location')
    plt.axhline(y=overall_mean_error_proj, color='green', linestyle='--', linewidth=2, label=f'Overall Mean Error: {overall_mean_error_proj:.2f} pixels')
    plt.axhline(y=rms_error_proj, color='red', linestyle='-', linewidth=2, label=f'RMS Error: {rms_error_proj:.2f} pixels')
    plt.xlabel('Image Index')
    plt.ylabel('Reprojection Error (pixels)')
    plt.title('Projector Reprojection Error per Image')
    plt.xticks(x_positions)
    plt.legend()
    plt.tight_layout()
    graph_path = os.path.join(Proj_folder, 'Projector_Reprojection_Error.png')
    plt.savefig(graph_path)

    # Get the extrinsic parameters for the first location
    first_rvec = rvecs_proj[0]
    first_tvec = tvecs_proj[0]

    # Convert the first rotation vector to a rotation matrix
    R, _ = cv2.Rodrigues(first_rvec)

    # Form the 3x4 extrinsic matrix
    extrinsic_matrix_proj = np.hstack((R, first_tvec))

    params['CameraParameters2'] = {
        'mtx': mtx_proj, 
        'dist': dist_proj, 
        'extrinsic_matrix': extrinsic_matrix_proj  # Store the 3x4 matrix directly
    }

    print("Projector calibration completed and saved. Extrinsics saved for the first location as a 3x4 matrix.")


### Save calibration data ###
save_path = os.path.join(base_path, 'Calibration.pkl')
with open(save_path, 'wb') as f:
    pickle.dump(params, f)
print(f'Calibration data saved to {save_path}')



"""# Map camera image to projector image based on phase maps
for idx in range(pos_num):
    location = image_locations[idx]
    camera_img = cv2.imread(location, cv2.IMREAD_COLOR)
    h, w, _ = camera_img.shape

    # Initialize projector image
    projector_img = np.zeros((h, w, 3), dtype=np.uint8)
    
    cur_H = (Phase_map_hor[idx] * (Res[0] / (2 * np.pi))) + (Res[0] / 2)
    cur_V = (Phase_map_ver[idx] * (Res[1] / (2 * np.pi))) + (Res[1] / 2)

    for y in range(h):
        for x in range(w):
            if np.isnan(cur_H[y, x]) or np.isnan(cur_V[y, x]):
                continue  # Skip this pixel if phase data is NaN

            if dev_orien == 0:  # Vertical setup
                proj_x = int(Res[0] - cur_H[y, x])
                proj_y = int(cur_V[y, x])
            else:  # Horizontal setup
                proj_y = int(cur_H[y, x])
                proj_x = int(cur_V[y, x])

            if 0 <= proj_x < w and 0 <= proj_y < h:
                projector_img[proj_y, proj_x] = camera_img[y, x]

    proj_img_path = os.path.join(Proj_folder, f'Proj_Img_{os.path.basename(location)}.jpg')
    cv2.imwrite(proj_img_path, projector_img)
    cv2.imshow("Projector Image", projector_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()"""