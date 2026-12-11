import argparse
from pathlib import Path
from .server import create_server

def main() -> None:
    parser = argparse.ArgumentParser(description="Run the JARYAN Workstation local runtime.")
    parser.add_argument("--data-dir", type=Path, default=Path.home() / ".jaryan-workstation")
    parser.add_argument("--host", default="127.0.0.1", help="Loopback IP only")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = create_server(args.data_dir, args.host, args.port)
    print(f"JARYAN Workstation listening at http://{args.host}:{server.server_address[1]}/ui")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
