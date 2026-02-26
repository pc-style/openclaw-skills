# Blackjack Skill for OpenClaw

A skill that enables your OpenClaw agent to play blackjack with users, complete with card images.

## Setup

1. Install dependencies:
```bash
pip install pillow
```

2. Generate card images:
```bash
cd blackjack
python scripts/generate_cards.py
```

This will create 53 card images (52 cards + 1 card back) in the `assets/cards/` directory.

3. Install the skill in OpenClaw:
```bash
openclaw skill add ./blackjack
```

## Usage

Simply ask your OpenClaw agent to play blackjack:

- "Let's play blackjack"
- "Deal me in for blackjack"
- "Start a blackjack game"

The agent will:
- Deal cards and show them as images
- Track game state
- Follow standard blackjack rules
- Determine winners and handle payouts

## Features

- Visual card display using generated images
- Standard blackjack rules (dealer hits on 16, stands on 17)
- Proper ace handling (1 or 11)
- Blackjack detection (3:2 payout)
- Push detection (tie)

## Card Images

All card images are 200x280 pixels with rounded corners. The script generates:
- 52 playing cards (13 ranks × 4 suits)
- 1 card back for face-down dealer cards

## Game Flow

1. Agent deals 2 cards to player and 2 to dealer (one face down)
2. Player decides to hit or stand
3. If player doesn't bust, dealer reveals hidden card
4. Dealer plays according to rules
5. Winner is determined and displayed

## Requirements

- Python 3.6+
- Pillow (PIL) library
- OpenClaw gateway running

## License

MIT
