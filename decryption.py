import numpy as np

def swap_pixels(img):
    rows, cols, channels = img.shape

    for i in range(rows):
        for j in range(0, cols - 1, 2):
            temp = img[i, j].copy()
            img[i, j] = img[i, j + 1]
            img[i, j + 1] = temp

    return img

def xor_decrypt(img, key):
    return np.bitwise_xor(img, key)

def math_decrypt(img, key):
    return (img.astype(np.int16) - key) % 256

def decrypt_image(img, key):
    img = math_decrypt(img, key)
    img = xor_decrypt(img, key)
    img = swap_pixels(img)

    return img.astype(np.uint8)