import cv2
import numpy as np


DELIMITER = "#####END#####"


def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary):
    chars = []

    for i in range(0, len(binary), 8):
        byte = binary[i:i + 8]

        if len(byte) == 8:
            chars.append(chr(int(byte, 2)))

    return ''.join(chars)


def embed_data(image_path, output_path, data):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Could not read image.")

    data = data + DELIMITER
    binary_data = text_to_binary(data)

    height, width, channels = image.shape
    capacity = height * width * channels

    if len(binary_data) > capacity:
        raise ValueError(
            "Image is too small to store this data."
        )

    flat_image = image.flatten()

    for i, bit in enumerate(binary_data):
        flat_image[i] = (
            flat_image[i] & 254
        ) | int(bit)

    stego_image = flat_image.reshape(image.shape)

    cv2.imwrite(output_path, stego_image)


def extract_data(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Could not read image.")

    flat_image = image.flatten()

    bits = []

    for pixel in flat_image:
        bits.append(str(pixel & 1))

    binary = ''.join(bits)

    text = binary_to_text(binary)

    if DELIMITER not in text:
        raise ValueError(
            "No valid hidden data found."
        )

    return text.split(DELIMITER)[0]