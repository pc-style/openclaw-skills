#!/usr/bin/env python3
"""
Generate simple playing card images for the blackjack skill.
Requires: pillow
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Card dimensions
CARD_WIDTH = 200
CARD_HEIGHT = 280
CORNER_RADIUS = 15

# Colors
CARD_BG = (255, 255, 255)
RED = (220, 20, 60)
BLACK = (0, 0, 0)
BACK_COLOR = (0, 51, 153)
BORDER = (200, 200, 200)

# Suits
SUITS = {
    'hearts': ('♥', RED),
    'diamonds': ('♦', RED),
    'clubs': ('♣', BLACK),
    'spades': ('♠', BLACK)
}

RANKS = ['ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'jack', 'queen', 'king']
RANK_DISPLAY = {
    'ace': 'A', '2': '2', '3': '3', '4': '4', '5': '5',
    '6': '6', '7': '7', '8': '8', '9': '9', '10': '10',
    'jack': 'J', 'queen': 'Q', 'king': 'K'
}

def create_rounded_rectangle(size, radius, fill):
    """Create a rounded rectangle image."""
    img = Image.new('RGBA', size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([(0, 0), size], radius=radius, fill=fill)
    return img

def create_card(rank, suit):
    """Create a playing card image."""
    suit_symbol, color = SUITS[suit]
    rank_text = RANK_DISPLAY[rank]
    
    # Create card background
    img = create_rounded_rectangle((CARD_WIDTH, CARD_HEIGHT), CORNER_RADIUS, CARD_BG)
    draw = ImageDraw.Draw(img)
    
    # Draw border
    draw.rounded_rectangle([(2, 2), (CARD_WIDTH-2, CARD_HEIGHT-2)], 
                          radius=CORNER_RADIUS, outline=BORDER, width=3)
    
    # Try to use a nice font, fall back to default
    try:
        font_large = ImageFont.truetype("arial.ttf", 80)
        font_small = ImageFont.truetype("arial.ttf", 40)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Draw rank in top-left corner
    draw.text((20, 15), rank_text, fill=color, font=font_small)
    
    # Draw suit symbol in center
    draw.text((CARD_WIDTH//2 - 30, CARD_HEIGHT//2 - 40), 
             suit_symbol, fill=color, font=font_large)
    
    # Draw rank in bottom-right corner (upside down)
    img_rotated = img.rotate(180)
    draw_rotated = ImageDraw.Draw(img_rotated)
    draw_rotated.text((20, 15), rank_text, fill=color, font=font_small)
    img = img_rotated.rotate(180)
    
    return img

def create_card_back():
    """Create a card back image."""
    img = create_rounded_rectangle((CARD_WIDTH, CARD_HEIGHT), CORNER_RADIUS, BACK_COLOR)
    draw = ImageDraw.Draw(img)
    
    # Draw pattern
    for i in range(10, CARD_WIDTH-10, 20):
        for j in range(10, CARD_HEIGHT-10, 20):
            draw.ellipse([(i, j), (i+10, j+10)], fill=(255, 255, 255, 100))
    
    return img

def main():
    """Generate all card images."""
    # Create output directory
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'assets', 'cards')
    os.makedirs(output_dir, exist_ok=True)
    
    print("Generating card images...")
    
    # Generate all cards
    for suit in SUITS.keys():
        for rank in RANKS:
            filename = f"{rank}_{suit}.png"
            filepath = os.path.join(output_dir, filename)
            card = create_card(rank, suit)
            card.save(filepath)
            print(f"Created {filename}")
    
    # Generate card back
    back_filepath = os.path.join(output_dir, 'card_back.png')
    card_back = create_card_back()
    card_back.save(back_filepath)
    print(f"Created card_back.png")
    
    print(f"\n✓ Generated {len(RANKS) * len(SUITS) + 1} card images in {output_dir}")

if __name__ == '__main__':
    main()
