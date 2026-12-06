'''
CV Clean

Copyright: 2026, CV Heap LLC.
See LICENSE.txt for details.
'''
import importlib


# All supported and enabled filters, in the order they are applied
ALL_FILTERS = [
    'pii',
    'names',
    'dates',
    'numbers',
]


def apply_filters(blob, current_date = None):
    '''
    Return a text object with all filters applied.
    '''
    for filter_name in ALL_FILTERS:
        fltr = importlib.import_module(f'cvclean.filters.{filter_name}')
        blob = fltr.apply(blob)
    return blob
