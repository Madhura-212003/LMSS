"""A per-installation local secret; never distribute this generated file."""
import os
import secrets
import time
from pathlib import Path


def get_development_secret(path):
    path = Path(path)
    try:
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        # Another local process may still be writing its initial secret.
        for attempt in range(10):
            value = path.read_text(encoding='utf-8').strip()
            if value:
                break
            time.sleep(0.02)
    else:
        value = secrets.token_urlsafe(64)
        with os.fdopen(descriptor, 'w', encoding='utf-8') as stream:
            stream.write(value)
    if len(value) < 50:
        raise RuntimeError('The local development secret file is invalid. Set DJANGO_SECRET_KEY explicitly.')
    return value
