"""Validate external lecture sources without fetching user-supplied URLs."""
import re
from urllib.parse import urlparse, parse_qs
from ninja.errors import HttpError


def normalize_youtube_url(value):
    if not value.strip():
        return ''
    try:
        url = urlparse(value.strip())
        port = url.port
        host = (url.hostname or '').lower()
    except ValueError:
        raise HttpError(400, 'Enter a valid HTTPS YouTube video link')
    parts = url.path.strip('/').split('/')
    video_id = ''
    if url.scheme == 'https' and not url.username and not url.password and port in (None, 443):
        if host == 'youtu.be' and len(parts) == 1:
            video_id = parts[0]
        elif host in ('youtube.com', 'www.youtube.com', 'm.youtube.com'):
            if url.path == '/watch':
                video_id = parse_qs(url.query).get('v', [''])[0]
            elif len(parts) == 2 and parts[0] in ('embed', 'shorts', 'live'):
                video_id = parts[1]
    if not re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id):
        raise HttpError(400, 'Enter a valid HTTPS YouTube video link')
    return 'https://www.youtube.com/watch?v=' + video_id
