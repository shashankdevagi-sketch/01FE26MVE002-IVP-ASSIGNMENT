import cv2
import numpy as np
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()
image_path = filedialog.askopenfilename(
    title="Select Image for Binary Conversion",
    filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
)
if not image_path:
    raise SystemExit("No image selected.")

gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
if gray is None:
    raise FileNotFoundError(f"Could not read '{image_path}'.")

threshold = 127

# Binary matrix strictly containing 0 and 1
binary_01 = (gray > threshold).astype(np.uint8)

print("Unique values in binary matrix:", np.unique(binary_01))
print("Shape:", binary_01.shape)

# Scale to 0/255 for viewing and saving PNG
binary_display = binary_01 * 255
cv2.imwrite("exp5_binary.png", binary_display)

def fit_for_screen(image, max_w=900, max_h=700):
    h, w = image.shape[:2]
    scale = min(1.0, max_w / w, max_h / h)
    if scale < 1.0:
        return cv2.resize(image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    return image

cv2.imshow("Exp 5: Grayscale", fit_for_screen(gray))
cv2.imshow(f"Exp 5: Binary (T={threshold})", fit_for_screen(binary_display))
cv2.waitKey(0)
cv2.destroyAllWindows()