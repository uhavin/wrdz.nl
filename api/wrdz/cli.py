from argparse import ArgumentParser

from wrdz.db import create_db, load_words
from wrdz.update import download_wordlist


def main():
    parser = ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Download wordlist and provision database.")

    args = parser.parse_args()
    if args.command == "init":
        download_wordlist()
        create_db()
        load_words()
    else:
        parser.print_help()
