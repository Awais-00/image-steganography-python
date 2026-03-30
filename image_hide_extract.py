import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read images
cover = cv2.imread("images/cover_image.jpg")
secret = cv2.imread("images/secret_image.png")

# Resize secret image to match cover image size
secret = cv2.resize(secret, (cover.shape[1], cover.shape[0]))

print("Cover image shape:", cover.shape)
print("Secret image shape:", secret.shape)

# Keep upper 4 bits of cover image
cover_part = (cover >> 4) << 4

# Keep upper 4 bits of secret image
secret_part = secret >> 4

# Hide secret image inside cover image
stego = cover_part | secret_part

# Save hidden image
cv2.imwrite("outputs/q4_hidden_image.png", stego)

# Recover secret image
recovered_secret = (stego & 15) << 4

# Save recovered secret image
cv2.imwrite("outputs/q4_recovered_secret.png", recovered_secret)

# Save source copies
cv2.imwrite("outputs/q4_cover_image_copy.png", cover)
cv2.imwrite("outputs/q4_secret_image_copy.png", secret)

# Display results
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(cover, cv2.COLOR_BGR2RGB))
plt.title("Cover Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(cv2.cvtColor(secret, cv2.COLOR_BGR2RGB))
plt.title("Secret Image")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(cv2.cvtColor(stego, cv2.COLOR_BGR2RGB))
plt.title("Hidden / Stego Image")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(cv2.cvtColor(recovered_secret, cv2.COLOR_BGR2RGB))
plt.title("Recovered Secret Image")
plt.axis("off")

plt.show()

print("Q4 completed successfully.")