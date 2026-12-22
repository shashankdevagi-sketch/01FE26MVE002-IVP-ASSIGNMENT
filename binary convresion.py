import cv2
import numpy as np

# 1. Read the color image (OpenCV loads images in BGR order)
image_path = r"C:/Users/User/OneDrive/Music/Pictures/WhatsApp Image 2026-05-30 at 9.21.15 PM.jpeg"
color_img = cv2.imread(image_path)

if color_img is None:
    raise FileNotFoundError(f"Could not load '{image_path}'. Check the file path in Thonny.")

# 2. Convert BGR -> RGB and combine into grayscale intensity
rgb_img = cv2.cvtColor(color_img, cv2.COLOR_BGR2RGB)
R = rgb_img[:, :, 0].astype(np.float32)
G = rgb_img[:, :, 1].astype(np.float32)
B = rgb_img[:, :, 2].astype(np.float32)

gray_img = (0.299 * R + 0.587 * G + 0.114 * B).astype(np.uint8)

# 3. Convert grayscale to binary using thresholding
threshold = 127
binary_img = np.where(gray_img > threshold, 255, 0).astype(np.uint8)

# 4. Save and display outputs
cv2.imwrite("grayscale_output.png", gray_img)
cv2.imwrite("binary_output.png", binary_img)

cv2.imshow("1. Color Image", color_img)
cv2.imshow("2. Grayscale Image", gray_img)
cv2.imshow(f"3. Binary Image (T={threshold})", binary_img)

print(f"Image shape (H, W): {gray_img.shape}")
print(f"Intensity range: {gray_img.min()} to {gray_img.max()}")

cv2.waitKey(0)
cv2.destroyAllWindows()