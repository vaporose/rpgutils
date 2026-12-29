import argparse
from importlib.resources import files

from rpgutils.names.generators import PhoneticGenerator
from rpgutils.names.schemas import PersonNameSchema


def _positive_count(value):
    count = int(value)
    if count < 1:
        raise argparse.ArgumentTypeError("count must be positive")
    return count


def _generate(args):
    generator = PhoneticGenerator(args.language)
    for _ in range(args.count):
        if args.type == "person":
            print(PersonNameSchema(generator, generator, generator))
        else:
            print(generator.generate())


def register(subparsers):
    parser = subparsers.add_parser("names", help="Name generation tools")
    commands = parser.add_subparsers(required=True)
    generate = commands.add_parser("generate", help="Generate names, one per line")
    languages = files("rpgutils.names.data").joinpath("languages")
    choices = sorted(path.name.removesuffix(".json") for path in languages.iterdir()
                     if path.name.endswith(".json"))
    generate.add_argument("--language", choices=choices, default="english",
                          help="Language profile (default: english)")
    generate.add_argument("--type", choices=["word", "person"], default="word",
                          help="Single word or three-part person name (default: word)")
    generate.add_argument("--count", type=_positive_count, default=1,
                          help="Number of names to print (default: 1)")
    generate.set_defaults(run=_generate)
