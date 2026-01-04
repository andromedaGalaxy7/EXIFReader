from PIL import Image

# Open the image file
img = Image.open("Assets\\background.jpg")

# Display the image
img.thumbnail((150, 100))
img.show()

img.save("D:\\hululu.webp")