import argparse
import logging


def init():
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true", help="Enable INFO logs")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO if args.debug else logging.WARNING)
