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


def apply_filters(blob):
    '''
    Return a text object with all filters applied.
    '''
    doc = Document(blob)
    for filter_name in ALL_FILTERS:
        cv_filter = importlib.import_module(f'cvclean.filters.{filter_name}')
        cv_filter.apply(doc)
    return doc.body


class Document:
    '''
    Current state of document being reviewed.
    '''

    def __init__(self, document_text):
        '''
        Do init things
        '''
        self.body = document_text
