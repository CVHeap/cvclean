'''
CV Clean: UUID Generator
'''
import random
import string


# Singleton: Random number generator (from seed)
_RNG = None

# Character set used for new IDS
CHARACTER_SET = string.ascii_letters + string.digits


def seed(value):
    '''
    Set up random number generator using provided seed value.
    '''
    global _RNG  # pylint: disable=global-statement
    _RNG = random.Random(value)


def new(length=4):
    '''
    Return a new pseudo-random identifier.
    '''
    if not _RNG:
        raise SystemExit('Missing Seed!')
    return ''.join(_RNG.choices(CHARACTER_SET, k=length))
