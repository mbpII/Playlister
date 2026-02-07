"""Query parser — uses an LLM via OpenRouter to extract structured music entities from natural language."""

import json
import os

import openai

SYSTEM_PROMPT = """\
You are a music knowledge expert and query parser. Your job is to take a user's natural language
playlist request and extract structured music entities from it.

Users speak in shorthand. They reference artists, albums, eras, songs, and vibes casually. Examples:
- "future dirty sprite 2017 Kodak and timestamp drake"
  → Future's Dirty Sprite 2 album, Kodak Black's 2017 era, Drake's "timestamp" vibe/era
- "90s outkast with some tribe called quest"
  → OutKast 1990s era, A Tribe Called Quest
- "sad boy hours weeknd and frank ocean blonde era"
  → The Weeknd (melancholy tracks), Frank Ocean's Blonde album era

You MUST respond with valid JSON only. No commentary, no markdown fences.

Output format:
{
  "entities": [
    {
      "artist": "Artist Name",
      "context": "album|era|song|vibe|general",
      "detail": "specific album name, year range, song title, or vibe description",
      "search_queries": ["list of 3-5 YouTube Music search queries that would find relevant tracks"]
    }
  ],
  "mood": "overall mood/vibe of the request (optional, null if unclear)",
  "track_count_hint": 20
}

Rules:
- Resolve slang and shorthand to actual artist/album/song names
- For era references (like "2017 Kodak"), include key projects from that year in search_queries
- For album references, include both full album tracks and standout singles in search_queries
- search_queries should be specific enough to find the RIGHT songs on YouTube Music
- Default track_count_hint to 20 unless the user implies otherwise
- If something is ambiguous, pick the most likely music interpretation
"""

DEFAULT_MODEL = "anthropic/claude-sonnet-4-5-20250929"


def parse_query(
    user_input: str,
    api_key: str | None = None,
    model: str | None = None,
) -> dict:
    """Parse natural language playlist request into structured music entities.

    Args:
        user_input: Raw user input like "future dirty sprite 2017 Kodak and timestamp drake"
        api_key: OpenRouter API key. Falls back to OPENROUTER_API_KEY env var.
        model: OpenRouter model ID. Defaults to anthropic/claude-sonnet-4-5-20250929.

    Returns:
        Parsed entity dict with artists, contexts, and search queries.
    """
    client = openai.OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key or os.environ.get("OPENROUTER_API_KEY"),
    )

    response = client.chat.completions.create(
        model=model or DEFAULT_MODEL,
        max_tokens=1024,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ],
    )

    raw = response.choices[0].message.content
    return json.loads(raw)
