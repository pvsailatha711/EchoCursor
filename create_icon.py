#!/usr/bin/env python3
"""
Create EchoCursor Icon
Generates application icon and banner images
"""

from PIL import Image, ImageDraw, ImageFont
import os


def create_app_icon(size=256):
    """Create application icon"""
    # Create image with transparent background
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Colors
    bg_color = (255, 107, 53, 255)  # Orange #FF6B35
    mic_color = (255, 255, 255, 255)  # White
    pulse_color = (255, 140, 66, 200)  # Light orange with transparency
    
    # Draw background circle
    margin = size // 8
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=bg_color,
        outline=None
    )
    
    # Draw pulse rings
    for i in range(3):
        ring_margin = margin - (i + 1) * (size // 16)
        if ring_margin > 0:
            draw.ellipse(
                [ring_margin, ring_margin, size - ring_margin, size - ring_margin],
                fill=None,
                outline=pulse_color,
                width=size // 32
            )
    
    # Draw microphone
    center_x = size // 2
    center_y = size // 2
    
    # Mic capsule (vertical oval)
    mic_width = size // 6
    mic_height = size // 4
    draw.ellipse(
        [center_x - mic_width, center_y - mic_height,
         center_x + mic_width, center_y + mic_height // 2],
        fill=mic_color,
        outline=None
    )
    
    # Mic stand
    stand_width = size // 32
    stand_height = size // 6
    draw.rectangle(
        [center_x - stand_width, center_y + mic_height // 2,
         center_x + stand_width, center_y + mic_height // 2 + stand_height],
        fill=mic_color,
        outline=None
    )
    
    # Mic base
    base_width = size // 5
    base_height = size // 32
    draw.rectangle(
        [center_x - base_width, center_y + mic_height // 2 + stand_height,
         center_x + base_width, center_y + mic_height // 2 + stand_height + base_height],
        fill=mic_color,
        outline=None
    )
    
    return img


def create_banner(width=800, height=200):
    """Create application banner"""
    # Create image
    img = Image.new('RGB', (width, height), (255, 107, 53))  # Orange background
    draw = ImageDraw.Draw(img)
    
    # Draw decorative elements
    # Left side microphone icon
    icon_size = height - 40
    icon = create_app_icon(icon_size)
    img.paste(icon, (20, 20), icon)
    
    # Text
    try:
        # Try to use a nice font
        font_large = ImageFont.truetype("arial.ttf", 60)
        font_small = ImageFont.truetype("arial.ttf", 24)
    except:
        # Fallback to default font
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Title
    title_text = "EchoCursor"
    draw.text((icon_size + 60, 50), title_text, fill=(255, 255, 255), font=font_large)
    
    # Subtitle
    subtitle_text = "Voice Typing at Your Cursor"
    draw.text((icon_size + 60, 130), subtitle_text, fill=(255, 255, 255), font=font_small)
    
    # Decorative cursor
    cursor_x = width - 100
    cursor_y = height // 2
    # Draw cursor line (blinking cursor)
    draw.rectangle(
        [cursor_x, cursor_y - 30, cursor_x + 3, cursor_y + 30],
        fill=(255, 255, 255)
    )
    
    return img


def main():
    """Generate all icons and banners"""
    print("=" * 60)
    print("EchoCursor Icon Generator")
    print("=" * 60)
    print()
    
    # Create assets directory
    assets_dir = "assets"
    os.makedirs(assets_dir, exist_ok=True)
    
    # Generate icons in multiple sizes
    sizes = [16, 32, 48, 64, 128, 256, 512]
    
    print("Generating icons...")
    for size in sizes:
        icon = create_app_icon(size)
        filename = f"{assets_dir}/icon_{size}x{size}.png"
        icon.save(filename)
        print(f"  ✅ Created {filename}")
    
    # Generate main icon
    main_icon = create_app_icon(256)
    main_icon.save(f"{assets_dir}/echocursor_icon.png")
    print(f"  ✅ Created {assets_dir}/echocursor_icon.png")
    
    # Generate banner
    print("\nGenerating banner...")
    banner = create_banner(800, 200)
    banner.save(f"{assets_dir}/banner.png")
    print(f"  ✅ Created {assets_dir}/banner.png")
    
    # Generate README header
    print("\nGenerating README header...")
    header = create_banner(1200, 300)
    header.save(f"{assets_dir}/readme_header.png")
    print(f"  ✅ Created {assets_dir}/readme_header.png")
    
    print()
    print("=" * 60)
    print("✅ All assets generated successfully!")
    print("=" * 60)
    print()
    print(f"Assets saved to: {os.path.abspath(assets_dir)}/")
    print()


if __name__ == "__main__":
    main()

