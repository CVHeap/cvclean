#!/usr/bin/env python3
'''
CV Clean: Test Framework
'''
import datetime
import pytest

# CV Heap
import filters.dates


def read(document):
    '''
    Return entire file from test data.
    '''
    with open(f'test/data/{document}', 'r') as fh:
        return fh.read().strip()


@pytest.fixture
def mock_date(monkeypatch):
    '''
    Make datetime return static date, for predictable testing.
    '''
    class ReferenceDatetime(datetime.datetime):

        @classmethod
        def now(self, timezone=None):
            return datetime.datetime(2027, 1, 1)

    class ReferenceDate(datetime.date):

        @classmethod
        def today(self):
            return datetime.date(2027, 1, 1)

    # Force a static date for naked pytest
    monkeypatch.setattr(filters.dates.datetime, 'datetime', ReferenceDatetime)
    monkeypatch.setattr(filters.dates.datetime, 'date', ReferenceDate)
