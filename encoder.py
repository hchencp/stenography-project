import os
from PIL import Image

def text_to_binary(text):
    """Converts a string into a continuous sequence of 8-bit binary."""
    return ''.join([format(ord(char), "08b") for char in text])

def encode_image(image_path, secret_message, output_path):
    # Open the image and ensure it's in standard RGB mode
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()

    # Append the stopping marker so the decoder knows when to quit
    message = secret_message + "====EOF===="
    binary_msg = text_to_binary(message)
    msg_len = len(binary_msg)
    bit_idx = 0

    # Check if the image has enough pixels to hold the message
    if msg_len > img.width * img.height * 3:
        raise ValueError("Error: The image is too small to hold this message.")

    # Loop through every pixel
    for y in range(img.height):
        for x in range(img.width):
            # If we still have bits to hide, modify the channels
            if bit_idx < msg_len:
                r, g, b = pixels[x, y]

                # Modify the Red channel
                if bit_idx < msg_len:
                    r = (r & ~1) | int(binary_msg[bit_idx])
                    bit_idx += 1
                    
                # Modify the Green channel
                if bit_idx < msg_len:
                    g = (g & ~1) | int(binary_msg[bit_idx])
                    bit_idx += 1
                    
                # Modify the Blue channel
                if bit_idx < msg_len:
                    b = (b & ~1) | int(binary_msg[bit_idx])
                    bit_idx += 1

                # Save the altered colors back to the pixel
                pixels[x, y] = (r, g, b)
            else:
                # Message is fully hidden, break out of the loop
                break
                
    # Save as a lossless PNG to prevent compression from destroying the bits
    img.save(output_path, "PNG")
    print(f"Message encoded and saved as {output_path}")


if __name__ == "__main__":
    print("--- LSB Steganography Encoder ---")
    
    # 1. inpute file
    user_image = input("Enter the file name of the original image: ")
    
    # 2. input message
    user_message = input("Enter the secret message you want to hide: ")
    
    # 3. Check if the file if exist 
    if not os.path.exists(user_image):
        print(f"[-] Error: Could not find '{user_image}'. Make sure it is in the exact same folder as this script.")
    else:
        # 4. Automatically generate the output file name in the same directory
        file_name, _ = os.path.splitext(user_image)
        output_image = file_name + "_stego.png"
        
        print("\nStarting encoding process...")
        encode_image(user_image, user_message, output_image)