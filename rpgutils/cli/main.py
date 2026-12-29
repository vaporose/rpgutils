import argparse

from . import names


def main(argv=None):
    parser = argparse.ArgumentParser(prog="rpgutils")
    subparsers = parser.add_subparsers(required=True)
    names.register(subparsers)
    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
