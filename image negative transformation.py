import cv2
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()
image_path = filedialog.askopenfilename(
    title="Select Image for Negative Transformation",
    filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
)
if not image_path:
    raise SystemExit("No image selected.")

img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
if img is None:
    raise FileNotFoundError(f"Could not read '{image_path}'.")

# Negative transformation: s = 255 - r
negative_img = 255 - img
import cv2
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()
image_path = filedialog.askopenfilename(
    title="Select Image for Negative Transformation",
    filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
)
if not image_path:
    raise SystemExit("No image selected.")

img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
if img is None:
    raise FileNotFoundError(f"Could not read '{image_path}'.")

# Negative transformation: s = 255 - r
negative_img = 255 - img
cv2.imwrite("exp4_negative.png", negative_img)

def fit_for_screen(image, max_w=900, max_h=700):
    h, w = image.shape[:2]
    scale = min(1.0, max_w / w, max_h / h)
    if scale < 1.0:
        return cv2.resize(image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    return image

cv2.imshow("Exp 4: Original", fit_for_screen(img))
cv2.imshow("Exp 4: Negative", fit_for_screen(negative_img))
cv2.waitKey(0)
cv2.destroyAllWindows()