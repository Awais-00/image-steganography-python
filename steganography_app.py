from PIL import Image

def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)

def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    text = ''.join(chr(int(char, 2)) for char in chars if len(char) == 8)
    return text

def encode_image(image_path, secret_message, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    secret_message += "#####"
    binary_message = text_to_binary(secret_message)
    data_index = 0

    width, height = img.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            if data_index < len(binary_message):
                r = (r & ~1) | int(binary_message[data_index])
                data_index += 1

            if data_index < len(binary_message):
                g = (g & ~1) | int(binary_message[data_index])
                data_index += 1

            if data_index < len(binary_message):
                b = (b & ~1) | int(binary_message[data_index])
                data_index += 1

            pixels[x, y] = (r, g, b)

            if data_index >= len(binary_message):
                img.save(output_path)
                print("Message encoded successfully.")
                return

    print("Message is too large for this image.")

def decode_image(image_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    width, height = img.size
    binary_data = ""

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_text = ""

    for byte in all_bytes:
        if len(byte) == 8:
            decoded_text += chr(int(byte, 2))
            if decoded_text.endswith("#####"):
                print("Hidden message:", decoded_text[:-5])
                return decoded_text[:-5]

    print("No hidden message found.")
    return ""

def main():
    print("Image Steganography Application")
    print("1. Encode Message")
    print("2. Decode Message")

    choice = input("Enter your choice: ")

    if choice == "1":
        image_path = input("Enter input image path: ")
        message = input("Enter secret message: ")
        output_path = input("Enter output image path: ")
        encode_image(image_path, message, output_path)

    elif choice == "2":
        image_path = input("Enter encoded image path: ")
        decode_image(image_path)

    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()