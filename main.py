import sys, os
from PIL import Image

#Get the source and dist directories for the images.
source = sys.argv[1]
dist = sys.argv[2]
new_format = sys.argv[3]

#Check if dist exists, otherwise create it.
if not os.path.isdir(dist):
    os.makedirs(dist, exist_ok=True)

#Loop through the source directory to get the images.
source_images = os.listdir(source)

#Convert the images to desired format.
for file in source_images:
    clean_name = os.path.splitext(file)[0]
    image = Image.open(f"{source}{file}")
    #Save the images to the dist directory.
    image.save(f"{dist}{clean_name}.{new_format}", f"{new_format}")