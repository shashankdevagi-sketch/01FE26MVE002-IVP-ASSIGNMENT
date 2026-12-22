from PIL import Image
img=Image.open("C:/Users/User/OneDrive/Music/Pictures/WhatsApp Image 2026-05-30 at 9.21.15 PM.jpeg")
img.show()
gray=img.convert("L")
gray.show()
