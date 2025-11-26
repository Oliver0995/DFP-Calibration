import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import savemat
import cv2
import pickle
from TOOLBOX.multifreq2 import multi_frequency_unwrap2
import open3d as o3d

# Load calibration data
base_path = 'Calibration'
calibration_file = os.path.join(base_path, 'Calibration.pkl')

with open(calibration_file, 'rb') as f:
    params = pickle.load(f)

# Accessing calibration data
cam_mtx = params['CameraParameters1']['mtx']
cam_dist = params['CameraParameters1']['dist']
cam_extrinsic = params['CameraParameters1']['extrinsic_matrix']
#cam_tvecs = params['CameraParameters1']['tvecs']

proj_mtx = params['CameraParameters2']['mtx']
proj_dist = params['CameraParameters2']['dist']
proj_extrinsic = params['CameraParameters2']['extrinsic_matrix']
#proj_tvecs = params['CameraParameters2']['tvecs']

# Settings
height = 1140
width = 912
Res = [height, width]
dev_orien = 1
filename = 'Calibration'
unwrap = 'hierarchical'
device = 1
Period = 18
Phase_num = 9
Phase_num_2 = 6
dim = 0 if dev_orien == 1 else 1
pos_num = 1
acc_factor = 3

# Create directories
os.makedirs(filename, exist_ok=True)
images_folder = os.path.join(filename, 'object')
os.makedirs(images_folder, exist_ok=True)

# Processing for each position
for k in range(pos_num):
    # Generate the phase map
    Phase_map = multi_frequency_unwrap2(images_folder, device, Period, Phase_num, dim, unwrap, Res, Phase_num_2)

# Visualize results
plt.figure()
plt.imshow(Phase_map, cmap='viridis')
plt.colorbar()
plt.title(f'Phase Map for Position {k}')
plt.show()

# Save the data as .mat file
pos_dir = os.path.join(filename, f'pos_{k+1}')
os.makedirs(pos_dir, exist_ok=True)
savemat(os.path.join(pos_dir, 'Phase_map.mat'), {'Phase_map': Phase_map})
print(f'Phase map for position {k+1} saved.')

# Undistort phase map and apply scale factor
Phase_map = cv2.undistort(Phase_map, cam_mtx, cam_dist)
scale = 1.0 / acc_factor
resized_phase_map = cv2.resize(Phase_map, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)

plt.figure()
plt.imshow(resized_phase_map, cmap='viridis')
plt.colorbar()
plt.title(f'Phase Map for Position {k}')
plt.show()

ResCam = resized_phase_map.shape
y = np.arange(1, ResCam[0] + 1)  # number of rows
x = np.arange(1, ResCam[1] + 1)  # number of columns

# Create pixel coordinate map
X, Y = np.meshgrid(x, y)

# Flatten out
x_c = X.ravel().astype(np.float64)
y_c = Y.ravel().astype(np.float64)

# Hierarchical unwrapping method
if dev_orien == 0:  # vertical setup, horizontal fringe
    x_p = Res[0] - (resized_phase_map.ravel() * (Period / (2 * np.pi)))
else:  # horizontal setup, vertical fringe
    x_p = resized_phase_map.ravel() * (2*Period / (2 * np.pi))

# Remove NaN values from x_p
valid_indices = ~np.isnan(x_p)
x_c = x_c[valid_indices]
y_c = y_c[valid_indices]
x_p = x_p[valid_indices]

# Remove scale factor prior to triangulation
x_c /= scale
y_c /= scale



# Convert rvecs to rotation matrices and ensure translation vectors have correct shape
H_c = np.dot(cam_mtx, cam_extrinsic)
H_p = np.dot(proj_mtx, proj_extrinsic)
print(f'Camera Projection Matrix (H_c):\n{cam_mtx}')
print(f'Camera Projection Matrix (H_c):\n{cam_extrinsic}')

H_cT = H_c.T
H_pT = H_p.T

# Print the matrices
print(f'Camera Projection Matrix (H_c):\n{H_c}')
print(f'Projector Projection Matrix (H_p):\n{H_p}')

x_w, y_w, z_w = [], [], []
for i in range(len(x_p)):
    # Compute coefficients for each point
    a1 = H_c[0, 0] - x_c[i] * H_c[2, 0]
    a2 = H_c[0, 1] - x_c[i] * H_c[2, 1]
    a3 = H_c[0, 2] - x_c[i] * H_c[2, 2]
    a4 = H_c[1, 0] - y_c[i] * H_c[2, 0]
    a5 = H_c[1, 1] - y_c[i] * H_c[2, 1]
    a6 = H_c[1, 2] - y_c[i] * H_c[2, 2]
    a7 = H_p[0, 0] - x_p[i] * H_p[2, 0]
    a8 = H_p[0, 1] - x_p[i] * H_p[2, 1]
    a9 = H_p[0, 2] - x_p[i] * H_p[2, 2]

    b1 = x_c[i] * H_c[2, 3] - H_c[0, 3]
    b2 = y_c[i] * H_c[2, 3] - H_c[1, 3]
    b3 = x_p[i] * H_p[2, 3] - H_p[0, 3]

    # Construct the matrix for inversion
    matrix = np.array([[a1, a2, a3],
                       [a4, a5, a6],
                       [a7, a8, a9]])

    # Invert the matrix to get the transformation
    inverse_matrix = np.linalg.inv(matrix)

    Matrix2 = np.array([[b1],
                        [b2],
                        [b3]])


    # Calculate the 3D world coordinates
    result = np.dot(inverse_matrix, Matrix2)
    x_w.append(result[0, 0])
    y_w.append(result[1, 0])
    z_w.append(result[2, 0])


XYZ = np.vstack((x_w, y_w, z_w)).T  # Negating y_w and z_w based on the MATLAB snippet

# Create an Open3D PointCloud object
cloud = o3d.geometry.PointCloud()
cloud.points = o3d.utility.Vector3dVector(XYZ)

# Visualize the point cloud
o3d.visualization.draw_geometries([cloud], window_name="Point Cloud Visualization")

# Construct the output file path
output_dir = os.path.join(filename, f'pos_{k+1}')
os.makedirs(output_dir, exist_ok=True)
output_file = os.path.join(output_dir, f'PtCloud_{k+1}.ply')

# Save the point cloud to a PLY file
o3d.io.write_point_cloud(output_file, cloud)

print(f'Point cloud saved to: {output_file}')

#print("x_w:", x_w)
#print("y_w:", y_w)
#print("z_w:", z_w)

# Compute the determinant
#D = a1 * (a5 * a9 - a6 * a8) - a2 * (a4 * a9 - a6 * a7) + a3 * (a4 * a8 - a5 * a7)
#point1 = ((-a6*a8)-(a5*))/((a2*a6*a7)-(a1*a6*a8)+(a3*a4*a8)+(a9*(a5*a1 - a2*a4))- a5*a3*a7)
#point2 = (-a6*a8)/((a2*a6*a7)-(a1*a6*a8)+(a3*a4*a8)+(a9*(a5*a1 - a2*a4))- a5*a3*a7)
#point3 = (-a6*a8)/((a2*a6*a7)-(a1*a6*a8)+(a3*a4*a8)+(a9*(a5*a1 - a2*a4))- a5*a3*a7)
#point4 = (-a6*a7)/((a2*a6*a7)-(a1*a6*a8)+(a3*a4*a8)+(a9*(a5*a1 - a2*a4))- a5*a3*a7)

# Calculate world coordinates
#x_w = (1.0 / D) * (((a5 * a9 - a6 * a8) * b1) + ((a3 * a8 - a2 * a9) * b2) + (a2 * a6 - a3 * a5) * b3)
#y_w = (1.0 / D) * (((a6 * a7 - a4 * a9) * b1)+ ((a1 * a9 - a3 * a7) * b2) + (a3 * a4 - a1 * a6) * b3)
#z_w = (1.0 / D) * ((a4 * a8 - a5 * a7) * b1 + (a2 * a7 - a1 * a8) * b2 + (a1 * a5 - a2 * a4) * b3)




"""XYZ = np.column_stack((x_w, -y_w, -z_w))

# Create the Open3D point cloud object
cloud = o3d.geometry.PointCloud()
cloud.points = o3d.utility.Vector3dVector(XYZ)

# Display the point cloud
o3d.visualization.draw_geometries([cloud])

# Save the point cloud to a file
pos_dir = os.path.join(filename, f'pos_{k + 1}')
os.makedirs(pos_dir, exist_ok=True)
cloud_path = os.path.join(pos_dir, f'PtCloud_{k + 1}.ply')
o3d.io.write_point_cloud(cloud_path, cloud)
print(f'Point cloud saved to {cloud_path}')"""