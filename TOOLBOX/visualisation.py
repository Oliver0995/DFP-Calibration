"""from matplotlib import pyplot as plt
import os
import numpy as np

def visualise_phase_map(phase_map, title, output_folder):
    "
    Visualize and save a phase map with two color maps: gray and jet.
    
    Args:
    phase_map (numpy.ndarray): The phase map to visualize.
    title (str): The title and part of the filename for the saved image.
    output_folder (str): The directory to save the images.
    "
    if isinstance(phase_map, np.ndarray) and phase_map.ndim == 2:
        # Save using gray colormap
        gray_image_path = os.path.join(output_folder, f'{title.replace(" ", "_")}_gray.png')
        plt.imshow(phase_map, cmap='gray')
        plt.colorbar()
        plt.title(f'{title} - Gray')
        plt.savefig(gray_image_path)
        plt.close()

        # Save using jet colormap
        jet_image_path = os.path.join(output_folder, f'{title.replace(" ", "_")}_jet.png')
        plt.imshow(phase_map, cmap='jet')
        plt.colorbar()
        plt.title(f'{title} - Jet')
        plt.savefig(jet_image_path)
        plt.close()"""

from matplotlib import pyplot as plt
import os
import numpy as np

from matplotlib import pyplot as plt
import os
import numpy as np

def visualise_phase_map(phase_map, title, output_folder):
    """Visualize and save a phase map with two color maps: gray and jet, dynamically adjusting the color scale to the data range in the phase map.
    
    Args:
    phase_map (numpy.ndarray): The unwrapped phase map to visualize.
    title (str): The title and part of the filename for the saved image.
    output_folder (str): The directory to save the images."""
    
    if isinstance(phase_map, np.ndarray) and phase_map.ndim == 2:
        valid_phase_map = phase_map[~np.isnan(phase_map)]  # Exclude NaN values from the phase map
        #if valid_phase_map.size == 0:
        #    print("Warning: No valid data points found in the phase map.")
        #    return  # Exit if no valid data to process

        min_phase = np.min(valid_phase_map)
        max_phase = np.max(valid_phase_map)
        print("Max phase value:", max_phase)
        print("Min phase value:", min_phase)
        
        # Save using gray colormap
        gray_image_path = os.path.join(output_folder, f'{title.replace(" ", "_")}_gray.png')
        plt.imshow(phase_map, cmap='gray', vmin=0, vmax=max_phase)  # Set vmin and vmax dynamically
        plt.colorbar(label='Phase (radians)')
        plt.title(f'{title} - Gray')
        plt.savefig(gray_image_path)
        plt.close()

        # Save using jet colormap
        jet_image_path = os.path.join(output_folder, f'{title.replace(" ", "_")}_jet.png')
        plt.imshow(phase_map, cmap='jet', vmin=0, vmax=max_phase)  # Set vmin and vmax dynamically
        plt.colorbar(label='Phase (radians)')
        plt.title(f'{title} - Jet')
        plt.savefig(jet_image_path)
        plt.close()

    """if isinstance(phase_map, np.ndarray) and phase_map.ndim == 2:
        valid_phase_map = phase_map[~np.isnan(phase_map)]  # Exclude NaN values from the phase map
        #if valid_phase_map.size == 0:
        #    print("Warning: No valid data points found in the phase map.")
        #    return  # Exit if no valid data to process

        min_phase = np.min(valid_phase_map)
        max_phase = np.max(valid_phase_map)
        print("Max phase value:", max_phase)
        print("Min phase value:", min_phase)
        
        # Prepare data for 3D plotting
        x = np.arange(phase_map.shape[1])
        y = np.arange(phase_map.shape[0])
        X, Y = np.meshgrid(x, y)

        # Save as 3D surface plot using plasma colormap
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(X, Y, phase_map, cmap='plasma', vmin=0, vmax=max_phase)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Phase (radians)')
        ax.set_title(f'{title} - 3D Surface (Plasma)')
        plt.colorbar(ax.plot_surface(X, Y, phase_map, cmap='plasma', vmin=0, vmax=max_phase))
        ax.set_zlim(0, max_phase)  # Set Z-axis limits from 0 to the maximum phase value

        # Save the figure
        surface_image_path = os.path.join(output_folder, f'{title.replace(" ", "_")}_3D_surface.png')
        fig.savefig(surface_image_path)
        plt.show()
        plt.close()"""
        
        