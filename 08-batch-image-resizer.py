from PIL import Image
import os

def resize_images(
    folder, size =(1200,900)
):
    for file in os.listdir(folder):
        if file.lower().endswith((".jpg", ".png")):
            img = Image.open(os.path.join(folder,file))
            img = img.resize(size)
            img.save(os.path.join(folder, f"resized_{file}"))

if __name__ == "__main__":
     resize_images(r"C:\Users\Mohamed\Pictures\Sample_images")