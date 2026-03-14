# LSB Image Steganography Tool

## Overview

This Python tool hides secret text messages inside standard image files using Least Significant Bit (LSB) steganography. It alters the pixel color data so slightly that the human eye cannot perceive the difference, allowing for covert data storage.

## Setup

1. Ensure Python 3 is installed on your machine.
2. Install the required image processing library by running this in your terminal:
   pip install Pillow

## How to Use

### 1. Hiding a Message (Encode)

1. Place your target image (e.g., `original.png`) in the exact same folder as the script.
2. Run the encoder from your terminal:
   python encoder.py
3. The script will prompt you for the image name and your secret message.
4. It will generate a new, lossless file (e.g., `original_stego.png`) containing your hidden text.

### 2. Extracting a Message (Decode)

1. Ensure your encoded image (e.g., `original_stego.png`) is in the same folder.
2. Run the decoder from your terminal:
   python decode.py
3. The script will prompt you for the encoded image name.
4. It will scan the pixels, extract the hidden bits, and print your secret message to the screen.

## Important Note

You must use lossless image formats (like PNG) for the output file. If the encoded image is compressed (such as converting it to a JPEG or sending it through a standard messaging app that compresses photos), the hidden binary data will be destroyed.
