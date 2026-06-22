import cv2
import random
import os

from encryption import encrypt_image
from decryption import decrypt_image

print("=" * 40)
print("ADVANCED IMAGE ENCRYPTION TOOL")
print("=" * 40)

image_path = input("Enter image path: ")

img = cv2.imread(image_path)

if img is None:
    print("Image not found!")
    exit()

key = random.randint(1, 255)

print(f"\nGenerated Secret Key: {key}")

with open("key.txt", "w") as file:
    file.write(str(key))

encrypted_img = encrypt_image(img.copy(), key)

os.makedirs("encrypted", exist_ok=True)

cv2.imwrite(
    "encrypted/encrypted_image.png",
    encrypted_img
)

print("\nImage Encrypted Successfully!")

choice = input("\nDecrypt Image? (yes/no): ")

if choice.lower() == "yes":

    with open("key.txt", "r") as file:
        key = int(file.read())

    encrypted = cv2.imread(
        "encrypted/encrypted_image.png"
    )

    decrypted = decrypt_image(
        encrypted.copy(),
        key
    )

    os.makedirs(
        "decrypted",
        exist_ok=True
    )

    cv2.imwrite(
        "decrypted/decrypted_image.png",
        decrypted
    )

    print("\nImage Decrypted Successfully!")