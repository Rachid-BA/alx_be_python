#!/usr/bin/env python3
"""
PayPal Advertising Video Generator
Creates a professional advertising video for PayPal with branding and messaging
"""

from moviepy.video.VideoClip import ColorClip, TextClip, ImageClip
from moviepy.video.compositing.CompositeVideoClip import CompositeVideoClip, concatenate_videoclips
from moviepy.video.fx.FadeIn import FadeIn
from moviepy.video.fx.FadeOut import FadeOut
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

# PayPal brand colors
PAYPAL_BLUE = "#0070BA"
PAYPAL_DARK_BLUE = "#003087"
PAYPAL_LIGHT_BLUE = "#009CDE"
WHITE = "#FFFFFF"

# Video settings
WIDTH = 1920
HEIGHT = 1080
FPS = 30

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_paypal_logo_image():
    """Create a simple PayPal logo representation"""
    img = Image.new('RGB', (WIDTH, HEIGHT), hex_to_rgb(PAYPAL_BLUE))
    draw = ImageDraw.Draw(img)
    
    # Create PayPal text logo
    try:
        font = ImageFont.truetype("/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf", 180)
    except:
        font = ImageFont.load_default()
    
    text = "PayPal"
    
    # Get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center the text
    x = (WIDTH - text_width) // 2
    y = (HEIGHT - text_height) // 2
    
    # Draw text with shadow effect
    draw.text((x+5, y+5), text, fill=hex_to_rgb(PAYPAL_DARK_BLUE), font=font)
    draw.text((x, y), text, fill=hex_to_rgb(WHITE), font=font)
    
    # Save temporary image
    img.save('/tmp/paypal_logo.png')
    return '/tmp/paypal_logo.png'

def create_text_scene(text, bg_color, text_color, duration=3, font_size=80):
    """Create a scene with text on colored background"""
    # Create background
    background = ColorClip(size=(WIDTH, HEIGHT), color=hex_to_rgb(bg_color), duration=duration)
    
    # Create text clip
    txt_clip = TextClip(
        text=text,
        font_size=font_size,
        color=text_color,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf',
        size=(WIDTH - 200, None),
        method='caption',
        text_align='center'
    )
    txt_clip = txt_clip.with_position('center').with_duration(duration)
    
    # Add fade effects
    txt_clip = txt_clip.with_effects([FadeIn(0.5), FadeOut(0.5)])
    
    # Composite
    return CompositeVideoClip([background, txt_clip])

def create_feature_scene(title, subtitle, bg_color, duration=3):
    """Create a scene highlighting a PayPal feature"""
    # Background
    background = ColorClip(size=(WIDTH, HEIGHT), color=hex_to_rgb(bg_color), duration=duration)
    
    # Title
    title_clip = TextClip(
        text=title,
        font_size=90,
        color=WHITE,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf',
        size=(WIDTH - 200, None),
        method='caption',
        text_align='center'
    )
    title_clip = title_clip.with_position(('center', HEIGHT // 3)).with_duration(duration)
    
    # Subtitle
    subtitle_clip = TextClip(
        text=subtitle,
        font_size=50,
        color=WHITE,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf',
        size=(WIDTH - 300, None),
        method='caption',
        text_align='center'
    )
    subtitle_clip = subtitle_clip.with_position(('center', HEIGHT // 2)).with_duration(duration)
    
    # Add animations
    title_clip = title_clip.with_effects([FadeIn(0.5)])
    subtitle_clip = subtitle_clip.with_effects([FadeIn(0.8), FadeOut(0.5)])
    
    return CompositeVideoClip([background, title_clip, subtitle_clip])

def create_logo_scene(duration=2):
    """Create opening scene with PayPal logo"""
    logo_path = create_paypal_logo_image()
    
    # Create logo clip
    logo_clip = ImageClip(logo_path, duration=duration)
    logo_clip = logo_clip.with_effects([FadeIn(0.5), FadeOut(0.5)])
    
    return logo_clip

def create_cta_scene(duration=3):
    """Create call-to-action ending scene"""
    background = ColorClip(size=(WIDTH, HEIGHT), color=hex_to_rgb(PAYPAL_BLUE), duration=duration)
    
    # Main CTA text
    cta_text = TextClip(
        text="Get Started Today",
        font_size=100,
        color=WHITE,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf'
    )
    cta_text = cta_text.with_position(('center', HEIGHT // 2 - 100)).with_duration(duration)
    
    # Website text
    website_text = TextClip(
        text="www.paypal.com",
        font_size=60,
        color=WHITE,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf'
    )
    website_text = website_text.with_position(('center', HEIGHT // 2 + 50)).with_duration(duration)
    
    # Add animations
    cta_text = cta_text.with_effects([FadeIn(0.5)])
    website_text = website_text.with_effects([FadeIn(0.8)])
    
    return CompositeVideoClip([background, cta_text, website_text])

def create_paypal_ad():
    """Create the complete PayPal advertising video"""
    print("Creating PayPal advertising video...")
    
    # Scene 1: Logo intro
    print("Creating logo scene...")
    scene1 = create_logo_scene(duration=2.5)
    
    # Scene 2: Opening message
    print("Creating opening scene...")
    scene2 = create_text_scene(
        "The Safer Way to Pay",
        PAYPAL_BLUE,
        WHITE,
        duration=3,
        font_size=100
    )
    
    # Scene 3: Feature 1 - Security
    print("Creating security feature scene...")
    scene3 = create_feature_scene(
        "Secure Payments",
        "Your financial information stays safe and encrypted",
        PAYPAL_DARK_BLUE,
        duration=3.5
    )
    
    # Scene 4: Feature 2 - Convenience
    print("Creating convenience feature scene...")
    scene4 = create_feature_scene(
        "Fast & Easy",
        "Send money to friends and family in seconds",
        PAYPAL_LIGHT_BLUE,
        duration=3.5
    )
    
    # Scene 5: Feature 3 - Global
    print("Creating global reach scene...")
    scene5 = create_feature_scene(
        "Shop Globally",
        "Pay in over 200 countries and 25 currencies",
        PAYPAL_BLUE,
        duration=3.5
    )
    
    # Scene 6: Feature 4 - Protection
    print("Creating buyer protection scene...")
    scene6 = create_feature_scene(
        "Buyer Protection",
        "Get your money back if something goes wrong",
        PAYPAL_DARK_BLUE,
        duration=3.5
    )
    
    # Scene 7: Call to action
    print("Creating call-to-action scene...")
    scene7 = create_cta_scene(duration=3)
    
    # Concatenate all scenes
    print("Combining all scenes...")
    final_video = concatenate_videoclips([
        scene1, scene2, scene3, scene4, scene5, scene6, scene7
    ], method="compose")
    
    # Export video
    output_path = "/vercel/sandbox/paypal_advertisement.mp4"
    print(f"Exporting video to {output_path}...")
    
    final_video.write_videofile(
        output_path,
        fps=FPS,
        codec='libx264',
        audio=False,
        preset='medium',
        threads=4
    )
    
    print(f"✓ Video created successfully: {output_path}")
    print(f"Duration: {final_video.duration:.1f} seconds")
    print(f"Resolution: {WIDTH}x{HEIGHT}")
    
    # Cleanup
    if os.path.exists('/tmp/paypal_logo.png'):
        os.remove('/tmp/paypal_logo.png')
    
    return output_path

if __name__ == "__main__":
    create_paypal_ad()
