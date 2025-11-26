from TOOLBOX.load_images import multi_frequency_load
from TOOLBOX.Phase_calc import Phase_calc
import numpy as np
from scipy.ndimage import uniform_filter
from scipy.ndimage import convolve
from scipy.ndimage import uniform_filter, convolve, median_filter
import matplotlib.pyplot as plt
import cv2


from TOOLBOX.load_images import multi_frequency_load
from TOOLBOX.Phase_calc import Phase_calc
import numpy as np
from scipy.ndimage import uniform_filter
from scipy.ndimage import convolve
from mpl_toolkits.mplot3d import Axes3D

def multi_frequency_unwrap(filename, device, period, phase_num, dim, unwrap, Res, phase_num_2):



    if dim == 1:
        high_period = 2*period
        med_freq_period = 6*high_period  # medium frequency period when dim is 1
        low_freq_period = Res[0]
        dim_label = 'Horizontal'  # low frequency period corresponds to 
    else:
        high_period = period   
        med_freq_period = 7*period  # medium frequency period when dim is 0
        low_freq_period = Res[1]
        dim_label = 'Vertical'  # low frequency period corresponds to width

    Images_high, Fringes_high, Fringe_data_high = multi_frequency_load(filename, device, high_period, phase_num, dim, Res)
    
    Phase = Phase_calc(Images_high, Fringe_data_high['phase'])

    if unwrap == 'hierarchical':         

        Images_medium, _, Fringe_data_medium = multi_frequency_load(filename, device, med_freq_period, phase_num_2, dim, Res)
        Phase_medium = Phase_calc(Images_medium, Fringe_data_medium['phase'])

        Images_low, _, Fringe_data_low = multi_frequency_load(filename, device, low_freq_period, phase_num_2, dim, Res)
        Phase_low = Phase_calc(Images_low, Fringe_data_low['phase'])

        K_medium = (Phase_low * (Fringe_data_low['T'] / Fringe_data_medium['T']) - Phase_medium) / (2 * np.pi)
        K_medium_r = np.round(K_medium)

        Phase_medium_unwrapped = Phase_medium + (2 * np.pi * K_medium_r)

        K = (Phase_medium_unwrapped * (Fringe_data_medium['T'] / Fringe_data_high['T']) - Phase) / (2 * np.pi)
        K_r = np.round(K)

        Phase_map = Phase + (2 * np.pi * K_r)

        """for phase, name in zip([Phase, Phase_medium, Phase_low], ['high', 'medium', 'low']):
            fig = plt.figure(figsize=(12, 8))
            plt.imshow(phase, cmap='plasma', vmin=np.nanmin(phase), vmax=np.nanmax(phase))
            plt.colorbar(label='Phase (radians)')
            plt.xlabel('X')
            plt.ylabel('Y')
            plt.title(f'{name.capitalize()} Phase Map ({dim_label})')
            fig.savefig(f'{name}_phase_map_{dim_label}.png')
            plt.show()"""        
    # Identify boundary pixels with small negative values
    boundary_condition = (Phase_map < 0) & (Phase_map > -0.15)

    # Set these boundary values to NaN
    Phase_map[boundary_condition] = np.nan



    max_value = np.nanmax(Phase_map)
    min_value = np.nanmin(Phase_map)
    print("Maximum value of phase map:", max_value)
    print("Minimum value of phase map:", min_value)
        


    
    """for phase, name in zip([Phase, Phase_medium, Phase_low], ['high', 'medium', 'low']):
        fig = plt.figure(figsize=(40, 30))
        x = np.arange(phase.shape[1])
        y = np.arange(phase.shape[0])
        X, Y = np.meshgrid(x, y)
        ax = fig.add_subplot(111, projection='3d')
        surf = ax.plot_surface(X, Y, phase, cmap='plasma', vmin=np.nanmin(phase), vmax=np.nanmax(phase))
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Phase')
        ax.set_title(f'{name.capitalize()} Phase Map ({dim_label})')
        ax.set_zlim(0, np.nanmax(phase))  # Ensure Z-axis starts from 0
        fig.savefig(f'{name}_phase_map_{dim_label}.png')
        plt.show()"""
    return Phase_map

"""def multi_frequency_unwrap(filename, device, period, phase_num, dim, unwrap, Res, phase_num_2):



    Images_high, Fringes_high, Fringe_data_high = multi_frequency_load(filename, device, period, phase_num, dim, Res)
    
    Phase = Phase_calc(Images_high, Fringe_data_high['phase'])

    if unwrap == 'hierarchical':
        if dim == 1:
            med_freq_period = 6*period  # medium frequency period when dim is 1
            low_freq_period = Res[0]/2  # low frequency period corresponds to 
        else:   
            med_freq_period = 7*period  # medium frequency period when dim is 0
            low_freq_period = Res[1]  # low frequency period corresponds to width

    Images_medium, _, Fringe_data_medium = multi_frequency_load(filename, device, med_freq_period, phase_num_2, dim, Res)
    Phase_medium = Phase_calc(Images_medium, Fringe_data_medium['phase'])

    Images_low, _, Fringe_data_low = multi_frequency_load(filename, device, low_freq_period, phase_num_2, dim, Res)
    Phase_low = Phase_calc(Images_low, Fringe_data_low['phase'])

    K_medium = (Phase_low * (Fringe_data_low['T'] / Fringe_data_medium['T']) - Phase_medium) / (2 * np.pi)
    K_medium_r = np.round(K_medium)

    Phase_medium_unwrapped = Phase_medium + (2 * np.pi * K_medium_r)

    K = (Phase_medium_unwrapped * (med_freq_period / Fringe_data_high['T']) - Phase) / (2 * np.pi)
    K_r = np.round(K)

    Phase_map = Phase + (2 * np.pi * K_r)

    # Remove outliers
 

    return Phase_map"""
