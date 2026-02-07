# Playlister

Contextually aware song query and playlist generator for YouTube Music.

## What it does

Turn natural language into YouTube Music playlists:

```
playlister future dirty sprite 2017 Kodak and timestamp drake
```

The system parses your shorthand — artist names, album references, eras, vibes — into structured queries, searches YouTube Music, and assembles a playlist.

## Setup

```bash
pip install -e .
```

Set your OpenRouter API key:
```bash
export OPENROUTER_API_KEY=your_key_here
```

For playlist creation, authenticate with YouTube Music:
```bash
ytmusicapi oauth  # creates oauth.json
```

## Usage

```bash
# Preview tracks (no playlist created)
playlister future dirty sprite 2017 Kodak --dry-run

# Create a playlist on YouTube Music
playlister future dirty sprite 2017 Kodak --auth oauth.json

# Custom title
playlister sad boy hours weeknd frank ocean --title "Late Night Vibes" --auth oauth.json
```
