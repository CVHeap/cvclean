'''
Tests that ensure dates are redacted with proper hints.
'''
import pytest
import re

# CV Heap
import filters.dates
from conftest import read


@pytest.mark.parametrize('cv', [
    'adler_quinn.md',
    'adler_sandie.md',
    'bearimy_janice.md',
    'bearimy_jeremy.md',
])
class TestDateFilter:

    @pytest.fixture(autouse=True)
    def setup_result(self, mock_date, cv):
        '''
        Send document through date filters and keep lowercase result.
        '''
        self.result = filters.dates.apply(read(cv)).lower()

    @pytest.mark.parametrize('known_date', [
        'october 2024', 'august 2021', 'march 2012', 'in 2015',
        'june 2012', 'february 2021', 'july 2023'])
    def test_no_known_dates(self, known_date):
        '''
        Check for known dates that should have been removed.
        '''
        assert known_date not in self.result

    def test_at_least_one_redaction(self):
        '''Ensure test documents have at least one redacted date/span'''
        assert '[date' in self.result

    @pytest.mark.parametrize('month', [
        'january', 'february', 'march', 'april', 'may', 'june', 'july',
        'august', 'september', 'october', 'november', 'december',
        'jan', 'feb', 'mar', 'apr', 'jun', 'jul',
        'aug', 'sep', 'sept', 'oct', 'nov', 'dec'])
    def test_all_month_names_redacted(self, month):
        '''
        Check for all months of the year.
        '''
        assert not re.search(rf'\b{month}\b', self.result)
