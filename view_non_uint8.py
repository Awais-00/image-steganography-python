import numpy as np
import matplotlib.pyplot as plt
import cv2

# Create a float32 image
img_float = np.random.rand(256, 256).astype(np.float32) * 500

print("Original float image")
print("Data type:", img_float.dtype)
print("Minimum value:", img_float.min())
print("Maximum value:", img_float.max())

plt.imshow(img_float, cmap='gray')
plt.title("Direct Display of float32 Image")
plt.colorbar()
plt.show()

# Normalize and convert to uint8
img_normalized = cv2.normalize(img_float, None, 0, 255, cv2.NORM_MINMAX)
img_uint8 = img_normalized.astype(np.uint8)

print("\nAfter normalization")
print("Data type:", img_uint8.dtype)
print("Minimum value:", img_uint8.min())
print("Maximum value:", img_uint8.max())

plt.imshow(img_uint8, cmap='gray')
plt.title("Normalized and Converted to uint8")
plt.show()

cv2.imwrite("outputs/q1_normalized_image.png", img_uint8)
print("\nNormalized image saved in outputs folder.")