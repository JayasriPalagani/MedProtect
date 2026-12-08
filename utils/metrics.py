import cv2
import numpy as np


def calculate_metrics(original_path, stego_path):

    original = cv2.imread(
        original_path,
        cv2.IMREAD_GRAYSCALE
    )

    stego = cv2.imread(
        stego_path,
        cv2.IMREAD_GRAYSCALE
    )

    if original is None:
        raise ValueError("Original image not found.")

    if stego is None:
        raise ValueError("Stego image not found.")

    if original.shape != stego.shape:
        raise ValueError(
            "Images must have the same dimensions."
        )

    original = original.astype(np.float64)
    stego = stego.astype(np.float64)

    mse = np.mean(
        (original - stego) ** 2
    )

    if mse == 0:
        psnr = float("inf")
    else:
        psnr = 10 * np.log10(
            (255 ** 2) / mse
        )

    return mse, psnr
