import os
import sys
import time
from PIL import Image

def decode_image(image_path):
    # Open the image and ensure it's in standard RGB mode
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()

    binary_msg = ""
    decoded_text = ""

    print("Scanning pixels and extracting bits:")
    print("--------------------------------------------------")

    # Loop through every pixel
    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]

            # Extract the Least Significant Bit from each channel
            binary_msg += str(r & 1)
            binary_msg += str(g & 1)
            binary_msg += str(b & 1)

            # Once we have 8 bits (1 byte), convert it into a character
            while len(binary_msg) >= 8:
                byte = binary_msg[:8]          # Grab the first 8 bits
                binary_msg = binary_msg[8:]    # Keep any leftover bits for the next loop
                
                # Convert the 8 bits into a text character
                new_char = chr(int(byte, 2))
                decoded_text += new_char
                # Print the character to the terminal on the same line
                print(new_char, end="", flush=True)
                time.sleep(0.02)
             

                # Check if the stopping marker has been completely spelled out
                if "====EOF====" in decoded_text:
                    # Return just the secret message, stripping off the marker
                    return decoded_text.split("====EOF====")[0]

    print("\n--------------------------------------------------")
    return "Error: No hidden message found."


if __name__ == "__main__":
    user_image = input("Enter the file name of the image to decode: ")
    if not os.path.exists(user_image):
        print(f"Error: Could not find '{user_image}'.")
    else:
        secret = decode_image(user_image)
        print(f" {secret}")
