"""Command-line entry point for ekta-qrx."""
import argparse
from pathlib import Path

from .core import decode_envelope, encode_envelope, write_qr_png


def main() -> int:
    parser = argparse.ArgumentParser(prog="ekta-qrx")
    commands = parser.add_subparsers(dest="command", required=True)
    enc = commands.add_parser("encode")
    enc.add_argument("input")
    enc.add_argument("output")
    enc.add_argument("--media-type", default="application/octet-stream")
    enc.add_argument("--compress", action="store_true")
    dec = commands.add_parser("decode")
    dec.add_argument("input")
    dec.add_argument("output")
    qr = commands.add_parser("qr")
    qr.add_argument("input")
    qr.add_argument("output")
    args = parser.parse_args()
    if args.command == "encode":
        payload = encode_envelope(Path(args.input).read_bytes(), args.media_type, args.compress)
        Path(args.output).write_bytes(payload)
    elif args.command == "decode":
        data, _meta = decode_envelope(Path(args.input).read_bytes())
        Path(args.output).write_bytes(data)
    else:
        write_qr_png(Path(args.input).read_bytes(), args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
