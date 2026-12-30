"""Command line for the project's optional local paper library."""
import argparse
from library import fetch, lookup

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List local papers and detected editions")
    sub.add_parser("index", help="Cache text of local PDFs for searches")
    download = sub.add_parser("fetch", help="Download one named arXiv version")
    download.add_argument("key")
    download.add_argument("version", help="For example, 1707.07252v2")
    find = sub.add_parser("find", help="Find a phrase and show physical PDF page numbers")
    find.add_argument("phrase")
    find.add_argument("key", nargs="?")
    page = sub.add_parser("page", help="Render one PDF page locally")
    page.add_argument("key")
    page.add_argument("number", type=int)
    args = parser.parse_args()
    if args.command == "fetch":
        fetch(args.key, args.version)
    elif args.command == "find":
        lookup(stem=args.key, query=args.phrase)
    elif args.command == "page":
        lookup(stem=args.key, page=args.number)
    else:
        lookup(index=args.command == "index")

if __name__ == "__main__":
    main()
