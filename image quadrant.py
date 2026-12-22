import cv2
import numpy as np
from tkinter import Tk, filedialog

# Pick an image safely (avoids path typos)
root = Tk()
root.withdraw()
image_path = filedialog.askopenfilename(
    title="Select RGB Image for Quadrant Manipulation",
    filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
)
if not image_path:
    raise SystemExit("No image selected.")

bgr = cv2.imread(image_path)
if bgr is None:
    raise FileNotFoundError(f"Could not read '{image_path}'.")

rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)

# Make dimensions even so H//2 and W//2 split cleanly
h, w, _ = rgb.shape
h -= h % 2
w -= w % 2
rgb = cv2.resize(rgb, (w, h))

qh, qw = h // 2, w // 2

# Prepare single-channel colorized quadrants
red_q = np.zeros((qh, qw, 3), dtype=np.uint8)
green_q = np.zeros((qh, qw, 3), dtype=np.uint8)
blue_q = np.zeros((qh, qw, 3), dtype=np.uint8)

red_q[:, :, 0] = cv2.resize(rgb[:, :, 0], (qw, qh))     # R only
green_q[:, :, 1] = cv2.resize(rgb[:, :, 1], (qw, qh))   # G only
blue_q[:, :, 2] = cv2.resize(rgb[:, :, 2], (qw, qh))    # B only
orig_q = cv2.resize(rgb, (qw, qh))                        # Original RGB

# Assemble 2x2 quadrants
top_row = np.hstack((red_q, green_q))
bottom_row = np.hstack((blue_q, orig_q))
quadrant_img = np.vstack((top_row, bottom_row))

# Save full-resolution output
bgr_out = cv2.cvtColor(quadrant_img, cv2.COLOR_RGB2BGR)
cv2.imwrite("exp2_quadrants.png", bgr_out)

# Scale down ONLY for viewing so all 4 quadrants fit on screen
max_h = 800
scale = min(1.0, max_h / quadrant_img.shape[0])
view_img = cv2.resize(
    bgr_out,
    (int(bgr_out.shape[1] * scale), int(bgr_out.shape[0] * scale)),
    interpolation=cv2.INTER_AREA
)

cv2.imshow("Exp 2: RGB Quadrants (R | G / B | RGB)", view_img)
cv2.waitKey(0)
cv2.destroyAllWindows()