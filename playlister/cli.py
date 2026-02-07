"""CLI entry point for Playlister."""

import click

from playlister.assembler import assemble_playlist


@click.command()
@click.argument("query", nargs=-1, required=True)
@click.option("--title", "-t", default=None, help="Custom playlist title.")
@click.option("--auth", "-a", default=None, help="Path to oauth.json or browser.json.")
@click.option("--dry-run", "-d", is_flag=True, help="Preview tracks without creating a playlist.")
@click.option("--api-key", "-k", default=None, help="OpenRouter API key (or set OPENROUTER_API_KEY).")
def main(query, title, auth, dry_run, api_key):
    """Generate a YouTube Music playlist from natural language.

    Example: playlister future dirty sprite 2017 Kodak and timestamp drake
    """
    user_input = " ".join(query)
    click.echo(f"Parsing: {user_input}\n")

    result = assemble_playlist(
        user_input,
        playlist_title=title,
        auth_path=auth,
        api_key=api_key,
        dry_run=dry_run,
    )

    # Display parsed entities
    click.echo("Understood:")
    for entity in result["parsed"].get("entities", []):
        detail = entity.get("detail", "")
        click.echo(f"  {entity['artist']} — {entity['context']}: {detail}")

    if result["parsed"].get("mood"):
        click.echo(f"  Mood: {result['parsed']['mood']}")

    # Display tracks
    click.echo(f"\nTracks ({result['track_count']}):")
    for i, track in enumerate(result["tracks"], 1):
        artists = ", ".join(track["artists"])
        click.echo(f"  {i:2d}. {track['title']} — {artists}")

    # Display playlist link if created
    if "url" in result:
        click.echo(f"\nPlaylist created: {result['url']}")
    elif dry_run:
        click.echo("\n(dry run — no playlist created)")
    else:
        click.echo("\n(no auth file provided — pass --auth to create playlist on YouTube Music)")


if __name__ == "__main__":
    main()
