import torch
from PIL import Image, ImageDraw, ImageFont
import matplotlib.pyplot as plt
import random
import numpy as np

# Create a simple synthetic image generator (no heavy model needed)
def generate_simple_landscape(prompt, width=512, height=512):
    """Generate a simple landscape image based on prompt keywords"""
    print(f"Generating simple landscape based on: '{prompt}'")
    
    # Create a new image with gradient background
    image = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(image)
    
    # Create sky gradient (blue to light blue)
    for y in range(height // 2):
        color_intensity = int(135 + (120 * y / (height // 2)))
        color = (100, 150, color_intensity)
        draw.line([(0, y), (width, y)], fill=color)
    
    # Create ground (green to brown gradient)
    for y in range(height // 2, height):
        progress = (y - height // 2) / (height // 2)
        green = int(100 + 50 * (1 - progress))
        brown = int(60 + 40 * progress)
        color = (brown, green, 50)
        draw.line([(0, y), (width, y)], fill=color)
    
    # Add mountains if mentioned in prompt
    if 'mountain' in prompt.lower():
        # Draw simple mountains
        mountain_points = [(0, height//2), (width//4, height//3), (width//2, height//2-50), 
                          (3*width//4, height//3), (width, height//2)]
        draw.polygon(mountain_points, fill=(80, 80, 120))
    
    # Add river if mentioned in prompt
    if 'river' in prompt.lower():
        # Draw simple river
        river_points = [(width//3, height), (width//3+20, height//2), 
                       (2*width//3-20, height//2), (2*width//3, height)]
        draw.polygon(river_points, fill=(100, 150, 200))
    
    # Add sun if sunset mentioned
    if 'sunset' in prompt.lower():
        draw.ellipse([width-100, 50, width-50, 100], fill=(255, 200, 100))
    
    return image

def generate_simple_caption(prompt, image_path):
    """Generate a simple caption based on prompt and basic image analysis"""
    prompt_lower = prompt.lower()
    caption_parts = []
    
    # Base description
    caption_parts.append("a landscape scene")
    
    # Add elements based on prompt
    if 'mountain' in prompt_lower:
        caption_parts.append("featuring mountains")
    if 'river' in prompt_lower:
        caption_parts.append("with a flowing river")
    if 'sunset' in prompt_lower:
        caption_parts.append("during sunset")
    if 'serene' in prompt_lower or 'peaceful' in prompt_lower:
        caption_parts.append("with a peaceful atmosphere")
    
    # Join parts into a coherent caption
    if len(caption_parts) == 1:
        return caption_parts[0]
    elif len(caption_parts) == 2:
        return f"{caption_parts[0]} {caption_parts[1]}"
    else:
        return f"{caption_parts[0]} {', '.join(caption_parts[1:-1])}, and {caption_parts[-1]}"

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")
print("Note: Using lightweight, offline image generation and captioning (< 10MB total)")

# Generate image from text prompt
print("Generating image...")
prompt = "a serene landscape with mountains and a river at sunset"
image = generate_simple_landscape(prompt)

# Display the generated image
plt.figure(figsize=(10, 6))
plt.imshow(image)
plt.axis("off")
plt.title(f"Generated Image: '{prompt}'")
plt.show()

# Save the image locally
image_path = "generated_image.png"
image.save(image_path)
print(f"Image saved as {image_path}")

# Generate caption using lightweight rule-based approach
print("Generating caption using rule-based approach...")
caption = generate_simple_caption(prompt, image_path)

print(f"Generated Caption: {caption}")
print("Process completed successfully!")
print(f"Total storage used: < 10MB (lightweight offline approach)")
