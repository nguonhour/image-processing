from pathlib import Path

import numpy as np
from PIL import Image


ROOT = Path(__file__).parent
IMAGE_DIR = ROOT / "image"
OUTPUT_DIR = ROOT / "output"


def convolve2d(image: np.ndarray, kernel: np.ndarray, padding_type: str = "replicate") -> np.ndarray:
    source = np.asarray(image, dtype=np.float32)
    kernel = np.asarray(kernel, dtype=np.float32)
    if kernel.ndim != 2 or kernel.shape[0] % 2 == 0 or kernel.shape[1] % 2 == 0:
        raise ValueError("kernel must be a 2-D array with odd dimensions")
    if padding_type not in {"zero", "replicate"}:
        raise ValueError("padding_type must be 'zero' or 'replicate'")

    radius_y, radius_x = kernel.shape[0] // 2, kernel.shape[1] // 2
    if source.ndim == 2:
        padded_shape = ((radius_y, radius_y), (radius_x, radius_x))
    elif source.ndim == 3:
        padded_shape = ((radius_y, radius_y), (radius_x, radius_x), (0, 0))
    else:
        raise ValueError("image must be a 2-D or 3-D array")
    mode = "constant" if padding_type == "zero" else "edge"
    padded = np.pad(source, padded_shape, mode=mode)
    result = np.zeros_like(source, dtype=np.float32)
    flipped = np.flip(kernel)
    for row in range(source.shape[0]):
        for column in range(source.shape[1]):
            window = padded[row : row + kernel.shape[0], column : column + kernel.shape[1]]
            if source.ndim == 2:
                result[row, column] = np.sum(window * flipped)
            else:
                result[row, column] = np.sum(window * flipped[:, :, None], axis=(0, 1))
    return result


def grayscale(image: np.ndarray) -> np.ndarray:
    if image.ndim == 2:
        return image.astype(np.float32)
    return (0.299 * image[..., 0] + 0.587 * image[..., 1] + 0.114 * image[..., 2]).astype(np.float32)


def save_array(array: np.ndarray, path: Path) -> None:
    Image.fromarray(np.clip(array, 0, 255).astype(np.uint8)).save(path)


def normalize(array: np.ndarray) -> np.ndarray:
    low, high = float(array.min()), float(array.max())
    if high <= low:
        return np.zeros_like(array, dtype=np.uint8)
    return ((array - low) * 255 / (high - low)).astype(np.uint8)


def gaussian_blur(image: np.ndarray) -> np.ndarray:
    kernel = np.array(
        [[1, 4, 6, 4, 1], [4, 16, 24, 16, 4], [6, 24, 36, 24, 6],
         [4, 16, 24, 16, 4], [1, 4, 6, 4, 1]], dtype=np.float32
    )
    return convolve2d(image, kernel / kernel.sum(), "replicate")
