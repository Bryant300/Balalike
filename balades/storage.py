"""Storage backends used by Balalike uploads.

Vercel Functions cannot persist files in the deployment filesystem, so
production uploads are sent to Vercel Blob. Local development keeps using the
normal Django filesystem storage.
"""

from __future__ import annotations

from pathlib import PurePosixPath
from uuid import uuid4

from django.core.files.storage import Storage
from django.core.files.utils import validate_file_name


class VercelBlobStorage(Storage):
    """Store uploaded files in a public Vercel Blob store."""

    def _save(self, name, content):
        from vercel.blob import sync as blob

        safe_name = validate_file_name(PurePosixPath(name).name)
        pathname = f"balades/{uuid4().hex}-{safe_name}"
        uploaded = blob.put_blob(
            pathname,
            content.read(),
            access="public",
            content_type=getattr(content, "content_type", None),
            add_random_suffix=False,
        )
        return uploaded.url

    def url(self, name):
        return name

    def exists(self, name):
        return False

    def size(self, name):
        from vercel.blob import sync as blob

        return blob.head_blob(name).size

    def delete(self, name):
        from vercel.blob import sync as blob

        if name:
            blob.delete_blob(name)

    def path(self, name):
        raise NotImplementedError("Vercel Blob files do not have a local path")
