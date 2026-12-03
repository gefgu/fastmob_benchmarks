"""Host-wide POSIX lock for benchmark entry points and their descendants."""

from __future__ import annotations

import fcntl
import json
import os
import secrets
import sys
from contextlib import contextmanager
from functools import wraps
from pathlib import Path

LOCK_PATH = "FASTMOB_BENCH_LOCK"
LOCK_FD = "FASTMOB_BENCH_LOCK_FD"
LOCK_TOKEN = "FASTMOB_BENCH_LOCK_TOKEN"
UNMEASURED_FLAGS = {"--child-mode", "--tables-from", "--list-cases", "--dry-run", "--help", "-h"}


class LockUnavailable(RuntimeError):
    pass


def lock_path() -> Path:
    default = Path(os.environ.get("XDG_RUNTIME_DIR") or "/tmp") / "fastmob_bench.lock"
    return Path(os.environ.get(LOCK_PATH) or default).absolute()


def lock_fds() -> tuple[int, ...]:
    token = os.environ.get(LOCK_TOKEN)
    if not token:
        return ()
    try:
        fd = int(os.environ[LOCK_FD])
        path = lock_path()
        inherited, current = os.fstat(fd), path.stat()
        if (inherited.st_dev, inherited.st_ino) != (current.st_dev, current.st_ino):
            return ()
        state = json.loads(os.pread(fd, 4096, 0))
        if not secrets.compare_digest(str(state["nonce"]), token):
            return ()
        witness = os.open(path, os.O_RDONLY)
        try:
            fcntl.flock(witness, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return (fd,)
        finally:
            os.close(witness)
    except (KeyError, OSError, ValueError):
        pass
    return ()


@contextmanager
def campaign_lock():
    inherited = lock_fds()
    if inherited:
        yield inherited[0]
        return
    path = lock_path()
    try:
        fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
    except OSError as exc:
        raise LockUnavailable(f"cannot open the benchmark lock {path}: {exc.strerror}") from exc
    previous = {key: os.environ.get(key) for key in (LOCK_PATH, LOCK_FD, LOCK_TOKEN)}
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise LockUnavailable(f"another benchmark holds {path}") from exc
        nonce = secrets.token_hex(24)
        os.ftruncate(fd, 0)
        os.write(fd, json.dumps({"pid": os.getpid(), "nonce": nonce}).encode())
        os.environ.update({LOCK_PATH: str(path), LOCK_FD: str(fd), LOCK_TOKEN: nonce})
        yield fd
    finally:
        for key, value in previous.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        # The inherited open-file description holds the lock while a benchmark descendant is alive.
        os.close(fd)


def campaign_entrypoint(function):
    @wraps(function)
    def guarded(*args, **kwargs):
        argv = args[0] if args else kwargs.get("argv")
        argv = sys.argv[1:] if argv is None else argv
        if any(arg.split("=", 1)[0] in UNMEASURED_FLAGS for arg in argv):
            return function(*args, **kwargs)
        try:
            with campaign_lock():
                return function(*args, **kwargs)
        except LockUnavailable as exc:
            print(str(exc), file=sys.stderr)
            return 2

    return guarded


def main() -> int:
    if sys.argv[1:] == ["--check"]:
        return 0 if lock_fds() else 1
    if len(sys.argv) < 3 or sys.argv[1] != "--":
        print("usage: python -m benchmarks._common.campaign_lock -- COMMAND [ARGS...]", file=sys.stderr)
        return 2
    try:
        with campaign_lock() as lock:
            os.set_inheritable(lock, True)
            os.execvp(sys.argv[2], sys.argv[2:])
    except (LockUnavailable, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
