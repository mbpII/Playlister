"""YouTube Music client — wraps ytmusicapi for search and playlist operations."""

from pathlib import Path

from ytmusicapi import YTMusic


def get_client(auth_path: str | None = None) -> YTMusic:
    """Initialize a YouTube Music client.

    Args:
        auth_path: Path to oauth.json or browser.json. If None, runs unauthenticated
                   (search works, but playlist creation requires auth).

    Returns:
        Authenticated (or unauthenticated) YTMusic instance.
    """
    if auth_path and Path(auth_path).exists():
        return YTMusic(auth_path)
    return YTMusic()


def search_tracks(client: YTMusic, query: str, limit: int = 5) -> list[dict]:
    """Search YouTube Music for tracks matching a query.

    Args:
        client: YTMusic instance.
        query: Search string (e.g. "Future March Madness").
        limit: Max results to return.

    Returns:
        List of track dicts with videoId, title, artists, album, duration.
    """
    results = client.search(query, filter="songs", limit=limit)
    tracks = []
    for item in results[:limit]:
        tracks.append({
            "videoId": item.get("videoId"),
            "title": item.get("title"),
            "artists": [a["name"] for a in item.get("artists", [])],
            "album": item.get("album", {}).get("name") if item.get("album") else None,
            "duration": item.get("duration"),
        })
    return tracks


def create_playlist(
    client: YTMusic,
    title: str,
    description: str = "",
    video_ids: list[str] | None = None,
    privacy: str = "PRIVATE",
) -> str:
    """Create a YouTube Music playlist and optionally add tracks.

    Args:
        client: Authenticated YTMusic instance.
        title: Playlist title.
        description: Playlist description.
        video_ids: List of video IDs to add.
        privacy: PRIVATE, PUBLIC, or UNLISTED.

    Returns:
        Playlist ID string.
    """
    playlist_id = client.create_playlist(title, description, privacy_status=privacy)

    if video_ids:
        client.add_playlist_items(playlist_id, video_ids)

    return playlist_id
