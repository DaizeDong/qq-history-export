"""Reach QQ captures by layout.json address inside the private companion (path-only checks)."""
from contextlib import contextmanager
from datetime import datetime, timezone
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import stat
import uuid

from qq_database import SIDECARS

ROOT = Path(__file__).resolve().parents[3]
CAPTURE = re.compile(r'([0-9]{5,20})-[0-9]{8}-[0-9]{6}')


def _physical_path(path):
    """Keep DATA on ordinary, single-link files without resolving away aliases."""
    path = Path(path).expanduser().absolute()
    if any(part.lower() == '.git' or ':' in part or part in ('.', '..')
           or part.endswith((' ', '.')) for part in path.parts[1:]):
        raise RuntimeError('Ambiguous or reserved DATA path')
    for node in (path, *path.parents):
        try:
            info = node.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 1024:
            raise RuntimeError('DATA path contains a link or reparse alias')
        if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode)):
            raise RuntimeError('DATA path is not an ordinary file or directory')
        if stat.S_ISREG(info.st_mode) and info.st_nlink != 1:
            raise RuntimeError('DATA file has an unproved hardlink alias')
    return path


def _check_data_aliases(path):
    for suffix in ('', '.lock', *SIDECARS):
        _physical_path(Path(str(path)+suffix))


@lru_cache(maxsize=None)
def _layout(selection):
    try:
        from fleet_guards.runtime import layout
    except ImportError as exc:
        raise RuntimeError('fleet_guards is not installed; run: pip install -e "$(git config --get fleet.guards)"') from exc
    lay = layout(source_root=str(ROOT))
    root = lay.companion_root(required=False)
    if root is None:
        raise RuntimeError('Uninitialized: set QQ_HISTORY_EXPORT_CONFIG to a private companion clone')
    root = _physical_path(root).resolve()
    if not (root/'.skill-config.json').is_file():
        raise RuntimeError('Uninitialized companion: run config_cli.py init (or migrate --apply)')
    if root.is_relative_to(ROOT) or ROOT.is_relative_to(root):
        raise RuntimeError('Output requires a companion outside this source repository')
    return lay


def layout():
    """The compiled layout bound to the companion, resolved once per selector value."""
    return _layout(os.environ.get('QQ_HISTORY_EXPORT_CONFIG'))


def capture_account(capture):
    match = CAPTURE.fullmatch(capture or '')
    if not match:
        raise ValueError('capture id must look like <account>-<yyyymmdd>-<hhmmss>')
    return match.group(1)


def new_capture(account):
    """Create a new, empty capture folder for one pull; never reuse an existing one."""
    capture = account+'-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')
    capture_account(capture)
    folder = _physical_path(layout().path('captures', capture=capture))
    folder.parent.mkdir(parents=True, exist_ok=True)
    folder.mkdir()
    return capture


def capture_file(address, capture):
    """The checked path of one part of a capture: capture-database, capture-evidence or capture-export."""
    capture_account(capture)
    path = _physical_path(layout().path(address, capture=capture))
    _check_data_aliases(path)
    return path


def scratch_dir():
    """The machine-local directory for frozen working copies."""
    return layout().write_path('snapshots')


class OutputCleanupError(RuntimeError):
    """An explicit commit-boundary receipt when transaction cleanup needs intervention."""

    def __init__(self, path, committed, failures, cause):
        self.receipt = dict(status='committed_cleanup_required' if committed else 'failed_cleanup_required',
                            committed=committed, output=str(path),
                            cleanup_paths=[str(item) for item, _ in failures],
                            cleanup_error_types=[type(exc).__name__ for _, exc in failures],
                            failure_type=type(cause).__name__ if cause else None)
        super().__init__(self.receipt['status']+': '+str(path))


@contextmanager
def atomic_output(path):
    """Exclusive writer with distinct uncommitted and committed cleanup failures."""
    path = Path(path)
    _check_data_aliases(path)
    lock = _physical_path(path.with_name(path.name+'.lock'))
    temporary = _physical_path(path.with_name('.'+path.name+'-'+uuid.uuid4().hex+'.partial'))
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_stream = lock.open('x', encoding='utf-8')
    temporary_created = False
    committed = False
    failure = None
    try:
        with lock_stream as stream:
            stream.write('QQ output transaction in progress\n')
        fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        temporary_created = True
        os.close(fd)
        yield temporary
        _physical_path(temporary)
        _check_data_aliases(path)
        os.replace(temporary, path)
        committed = True
    except BaseException as exc:
        failure = exc
        raise
    finally:
        cleanup_failures = []
        for item in (temporary if temporary_created else None, lock):
            try:
                if item is not None and item.exists():
                    item.unlink()
            except OSError as exc:
                cleanup_failures.append((item, exc))
        if cleanup_failures:
            raise OutputCleanupError(path, committed, cleanup_failures, failure) from (
                failure or cleanup_failures[0][1])


def write_bundle(path, bundle):
    with atomic_output(path) as temporary:
        temporary.write_text(json.dumps(bundle, ensure_ascii=True, indent=2)+'\n', encoding='utf-8')
    return path
