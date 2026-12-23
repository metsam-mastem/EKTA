from __future__ import annotations

import argparse
import getpass
import os
from pathlib import Path
from typing import Callable


def default_session_path(username: str) -> Path:
    return Path.home() / '.local' / 'share' / 'ekta' / 'credentials' / 'instagram' / f'session-{username}'


def login_and_save_session(username: str, session_path: str | Path | None = None, *, loader_factory: Callable[[], object] | None = None, password_prompt: Callable[[str], str] | None = None, two_factor_prompt: Callable[[str], str] | None = None, two_factor_exception=None) -> Path:
    username = username.strip()
    if not username or any(ch.isspace() for ch in username):
        raise ValueError('A valid Instagram username is required.')
    if loader_factory is None:
        try:
            from instaloader import Instaloader, TwoFactorAuthRequiredException
        except ImportError as exc:
            raise RuntimeError('Install the optional dependency: pip install instaloader') from exc
        loader_factory = Instaloader
        two_factor_exception = TwoFactorAuthRequiredException
    elif two_factor_exception is None:
        two_factor_exception = ()
    target = Path(session_path).expanduser() if session_path else default_session_path(username)
    target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    try:
        os.chmod(target.parent, 0o700)
    except OSError:
        pass
    if target.exists() or target.is_symlink():
        raise FileExistsError(f'Session file already exists: {target}')
    loader = loader_factory()
    password = (password_prompt or getpass.getpass)(f'Instagram password for {username} (hidden): ')
    if not password:
        raise ValueError('Password cannot be empty.')
    try:
        try:
            loader.login(username, password)
        except two_factor_exception:
            code = (two_factor_prompt or input)('Instagram two-factor code: ').strip()
            if not code:
                raise ValueError('Two-factor code is required.')
            loader.two_factor_login(code)
    finally:
        password = ''
    if loader.test_login() != username:
        raise RuntimeError('Authenticated username mismatch; session was not saved.')
    loader.save_session_to_file(str(target))
    if not target.is_file() or target.is_symlink():
        raise RuntimeError('Instaloader did not create a regular session file.')
    try:
        os.chmod(target, 0o600)
    except OSError:
        pass
    return target


def main() -> int:
    parser = argparse.ArgumentParser(prog='ici-instagram-login', description='Create a local Instaloader session using a hidden password prompt.')
    parser.add_argument('username')
    parser.add_argument('--session-file', help='Optional local session path; keep it private and outside Git.')
    args = parser.parse_args()
    try:
        path = login_and_save_session(args.username, args.session_file)
    except Exception as exc:
        parser.exit(2, f'Login/session setup failed: {exc}\\n')
    print(f'Session saved locally: {path}')
    print('Treat this file as a login credential. Do not upload or commit it.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())