"""Read Zarr v2 volumes chunk by chunk, from a folder, from the open-data bucket or from any web server."""
from __future__ import annotations

import json
import os
import re
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import urllib3
from numcodecs import get_codec

BUCKET = "https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/"
_POOL = urllib3.PoolManager(maxsize=96, retries=urllib3.Retry(5, backoff_factor=0.5), timeout=urllib3.Timeout(connect=15, read=60))   # without a limit one dead connection stops a whole run


def fetch(url: str) -> bytes | None:
    """The bytes behind a URL, None if there is nothing."""
    reply = _POOL.request("GET", url)
    if reply.status in (403, 404):
        return None
    if reply.status != 200:
        raise OSError(f"{url}: status {reply.status}")
    return reply.data


def list_bucket(prefix: str) -> list[str]:
    """All keys of the open-data bucket that start with ``prefix``."""
    keys, token = [], None
    while True:
        query = {"list-type": "2", "prefix": prefix}
        if token:
            query["continuation-token"] = token
        page = fetch(BUCKET + "?" + urllib.parse.urlencode(query)).decode()
        keys += re.findall("<Key>([^<]*)</Key>", page)
        more = re.search("<NextContinuationToken>([^<]*)<", page)
        if not more:
            return keys
        token = more[1]


class Volume:
    """One level of a Zarr v2 volume of bytes with cubic chunks (z, y, x).

    ``root`` is a folder, a full URL, or a key of the open-data bucket.
    """

    def __init__(self, root: str, level: int = 0):
        self.local = os.path.isdir(root)
        self.key = f"{root.rstrip('/')}/{level}"
        self.base = self.key if self.local or root.startswith("http") else BUCKET + self.key
        head = self._get(".zarray")
        if head is None:
            raise FileNotFoundError(f"no Zarr v2 array at {self.base}")
        meta = json.loads(head)
        chunks = meta["chunks"]
        if len(chunks) != 3 or len(set(chunks)) != 1 or np.dtype(meta["dtype"]) != np.uint8:
            raise ValueError(f"{self.base}: expected a 3D volume of bytes with cubic chunks")
        self.shape = np.array(meta["shape"])
        self.chunk = int(chunks[0])
        self.separator = meta.get("dimension_separator", ".")
        codec = get_codec(meta["compressor"]) if meta["compressor"] else None
        self._decode, self.encode = (codec.decode, codec.encode) if codec else (bytes, bytes)

    def _get(self, name: str) -> bytes | None:
        if not self.local:
            return fetch(f"{self.base}/{name}")
        path = os.path.join(self.base, *name.split("/"))
        if not os.path.exists(path):
            return None
        with open(path, "rb") as file:
            return file.read()

    def read(self, chunk) -> np.ndarray | None:
        """One chunk, None if it is not stored (empty)."""
        data = self._get(self.separator.join(str(int(k)) for k in chunk))
        if data is None:
            return None
        return np.frombuffer(self._decode(data), "u1").reshape((self.chunk,) * 3)

    def stored(self, z_rows) -> np.ndarray:
        """Indices (z, y, x) of the chunks to read in these rows; only the stored ones where they can be listed."""
        z_rows = [int(z) for z in z_rows]
        if self.local:
            names = [os.path.relpath(os.path.join(folder, f), self.base).replace(os.sep, "/")
                     for folder, _, files in os.walk(self.base) for f in files]
        elif self.base.startswith(BUCKET):
            key = self.base[len(BUCKET):]
            with ThreadPoolExecutor(32) as pool:
                parts = pool.map(lambda z: list_bucket(f"{key}/{z}{self.separator}"), z_rows)
                names = [name[len(key) + 1:] for part in parts for name in part]
        else:                                                    # a web server without a listing: ask for all of them
            rows, columns = (-(-self.shape[1:] // self.chunk)).tolist()
            return np.array([(z, y, x) for z in z_rows for y in range(rows) for x in range(columns)], int).reshape(-1, 3)
        pattern = re.compile(r"(\d+)%s(\d+)%s(\d+)" % ((re.escape(self.separator),) * 2))
        found = [tuple(map(int, m.groups())) for m in map(pattern.fullmatch, names) if m]
        return np.array([k for k in found if k[0] in set(z_rows)], int).reshape(-1, 3)
