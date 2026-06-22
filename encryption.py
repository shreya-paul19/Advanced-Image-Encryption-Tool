import numpy as np

def swap_pixels(img):
    rows, cols, channels = img.shape

    for i in range(rows):
        for j in range(0, cols - 1, 2):
            temp = img[i, j].copy()
            img[i, j] = img[i, j + 1]
            img[i, j + 1] = temp

    return img

def xor_encrypt(img, key):
    return np.bitwise_xor(img, key)

def math_encrypt(img, key):
    return (img.astype(np.uint16) + key) % 256

def encrypt_image(img, key):
    img = swap_pixels(img)
    img = xor_encrypt(img, key)
    img = math_encrypt(img, key)

    return img.astype(np.uint8)