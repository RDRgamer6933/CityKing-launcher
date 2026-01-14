#!/usr/bin/env python3
"""
Generate a simple icon for the Minecraft Launcher
This creates a basic green square icon (you can replace with your own)
"""

from PIL import Image, ImageDraw
from pathlib import Path

def create_icon():
    """Create a simple launcher icon"""
    launcher_dir = Path(__file__).parent / "Launcher"
    assets_dir = launcher_dir / "assets"
    icon_path = assets_dir / "launcher_icon.ico"
    
    assets_dir.mkdir(exist_ok=True)
    
    # Create a 256x256 icon
    icon_size = 256
    img = Image.new('RGBA', (icon_size, icon_size), color=(30, 30, 30, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw a green Minecraft-style square
    padding = 20
    draw.rectangle(
        [(padding, padding), (icon_size - padding, icon_size - padding)],
        fill=(45, 122, 45, 255),
        outline=(89, 178, 89, 255),
        width=3
    )
    
    # Draw "MC" text in the center
    try:
        from PIL import ImageFont
        font_size = 100
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        text = "MC"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (icon_size - text_width) // 2
        y = (icon_size - text_height) // 2
        
        draw.text((x, y), text, fill=(255, 255, 255, 255), font=font)
    except Exception as e:
        print(f"Note: Could not draw text on icon: {e}")
    
    # Save as ICO
    img.save(icon_path, format='ICO', sizes=[(256, 256)])
    print(f"✓ Icon created: {icon_path}")

if __name__ == "__main__":
    try:
        create_icon()
    except Exception as e:
        print(f"✗ Error creating icon: {e}")
        print("Note: You can install Pillow with: pip install Pillow")
