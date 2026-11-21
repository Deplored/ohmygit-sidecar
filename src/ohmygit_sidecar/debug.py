import logging


def init():
    logging.basicConfig()

def apply_verbose_logging(verbose: bool):
    logging.getLogger().setLevel(logging.INFO if verbose else logging.WARNING)

