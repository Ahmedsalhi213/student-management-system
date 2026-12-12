"""Start the web dashboard."""

from __future__ import annotations

import webbrowser
from threading import Timer

NAME = "web"
HELP = "start the web dashboard"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="do not open the browser")
    parser.set_defaults(handler=run)


def run(args) -> None:
    # Imported here so that the command line interface keeps working without Flask
    # installed when only the terminal commands are used.
    from ..web.app import create_app

    app = create_app(args.db)
    url = f"http://{args.host}:{args.port}"
    print(f"Student Management System dashboard running on {url}")
    if not args.no_browser:
        Timer(1.2, lambda: webbrowser.open(url)).start()
    app.run(host=args.host, port=args.port, debug=False)
