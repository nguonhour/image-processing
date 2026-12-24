import cv2
import numpy as np
from matplotlib import pyplot as plt


def compute_dft(image_path):

    img = cv2.imread(image_path, 0)
    if img is None:
        raise ValueError(f"Error: Could not load image at {image_path}")

    dft = cv2.dft(np.float32(img), flags=cv2.DFT_COMPLEX_OUTPUT)


    freq_spec = np.fft.fftshift(dft)
    
    return img, freq_spec

def compute_idft(freq_spec_filtered):


    f_ishift = np.fft.ifftshift(freq_spec_filtered)
    
    img_back_complex = cv2.idft(f_ishift)
    img_back = cv2.magnitude(img_back_complex[:,:,0], img_back_complex[:,:,1])
    
    cv2.normalize(img_back, img_back, 0, 255, cv2.NORM_MINMAX)
    
    img_back = np.abs(img_back)
    
    return img_back

def get_magnitude_spectrum(freq_spec):
    
    magnitude = cv2.magnitude(freq_spec[:,:,0], freq_spec[:,:,1])

    magnitude_log = np.log1p(magnitude)

    magnitude_spectrum = cv2.normalize(magnitude_log, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    return magnitude_spectrum


def create_low_pass_mask(shape, radius, type='ideal'):
    rows, cols = shape
    crow, ccol = rows // 2, cols // 2
    mask = np.zeros((rows, cols), np.float32)

    if type == 'ideal':
        cv2.circle(mask, (ccol, crow), radius, 1, -1)
        
    elif type == 'gaussian':
        y, x = np.ogrid[:rows, :cols]
        dist_sq = (x - ccol)**2 + (y - crow)**2
        sigma_sq = radius**2 
        mask = np.exp(-dist_sq / (2 * sigma_sq))
        
    return mask

def create_high_pass_mask(shape, radius, type='ideal'):
    return 1 - create_low_pass_mask(shape, radius, type)

def create_notch_mask(shape, spikes, radius=10):

    rows, cols = shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols), np.float32)

    for u, v in spikes:
        cv2.circle(mask, (ccol + u, crow + v), radius, 0, -1)
        cv2.circle(mask, (ccol - u, crow - v), radius, 0, -1)
        
    return mask


def apply_mask(freq_spec, mask):

    if len(mask.shape) == 2:
        mask = mask[:, :, np.newaxis]
    return freq_spec * mask


def display_processing(img, magnitude, mask, freq_spec_filtered, reconstructed):
    magnitude_after = get_magnitude_spectrum(freq_spec_filtered)
    
    plt.figure(figsize=(15, 10))

    plt.subplot(231)
    plt.imshow(img, cmap='gray')
    plt.title('1. Original Image'), plt.xticks([]), plt.yticks([])
    
    plt.subplot(232)
    plt.imshow(magnitude, cmap='gray')
    plt.title('2. Magnitude Spectrum'), plt.xticks([]), plt.yticks([])
    
    plt.subplot(233)
    plt.imshow(mask, cmap='gray')
    plt.title('3. Applied Mask'), plt.xticks([]), plt.yticks([])


    plt.subplot(234)
    plt.imshow(magnitude_after, cmap='gray')
    plt.title('4. Magnitude Spectrum after Masking'), plt.xticks([]), plt.yticks([])


    plt.subplot(235)
    plt.imshow(reconstructed, cmap='gray')
    plt.title('5. Reconstructed Image'), plt.xticks([]), plt.yticks([])
    

    plt.tight_layout()
    plt.show()

    