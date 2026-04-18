import sys
import os

try:
    from transformers import BlipProcessor, BlipForConditionalGeneration
    from PIL import Image
    import torch
    import requests
    from io import BytesIO
except ImportError:
    print("Missing libraries. Install using:")
    print("pip install transformers torch pillow requests")
    sys.exit(1)

MODEL_NAME = "Salesforce/blip-image-captioning-base"

def load_model():
    print("Loading model...")
    processor = BlipProcessor.from_pretrained(MODEL_NAME)
    model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = model.to(device)
    print("Model loaded on", device)
    return processor, model, device

def generate_caption(image, processor, model, device, conditional_text=None):
    if conditional_text:
        inputs = processor(image, conditional_text, return_tensors="pt").to(device)
    else:
        inputs = processor(image, return_tensors="pt").to(device)

    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=50)

    caption = processor.decode(output[0], skip_special_tokens=True)
    return caption

def load_image_from_path(path):
    return Image.open(path).convert("RGB")

def load_image_from_url(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return Image.open(BytesIO(response.content)).convert("RGB")

def main():
    print("Image Captioning AI")

    processor, model, device = load_model()

    while True:
        print("\n1. Image from file")
        print("2. Image from URL")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "3":
            break

        elif choice == "1":
            path = input("Enter image path: ").strip().strip('"')
            if not os.path.exists(path):
                print("File not found")
                continue
            try:
                image = load_image_from_path(path)
                print("Image loaded")
            except:
                print("Error loading image")
                continue

        elif choice == "2":
            url = input("Enter image URL: ").strip()
            try:
                image = load_image_from_url(url)
                print("Image loaded from URL")
            except:
                print("Error loading image")
                continue

        else:
            print("Invalid choice")
            continue

        print("Generating caption...")
        caption = generate_caption(image, processor, model, device)
        print("Caption:", caption)

        cond = input("Enter prompt (optional): ").strip()
        if cond:
            cond_caption = generate_caption(image, processor, model, device, conditional_text=cond)
            print("Conditional Caption:", cond_caption)

if __name__ == "__main__":
    main()