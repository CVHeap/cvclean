'''
Tests that numbers are redacted.
'''
import pytest

# CV Heap
import filters.numbers
from conftest import read


@pytest.mark.parametrize('cv', [
    'adler_quinn.md',
    'adler_sandie.md',
    'bearimy_janice.md',
    'bearimy_jeremy.md',
])
class TestNumberFilter:

    @pytest.fixture(autouse=True)
    def setup_result(self, cv):
        '''
        Send document through date filters and keep lowercase result.
        '''
        self.result = filters.numbers.apply(read(cv)).lower()

    def test_no_known_numbers(self):
        '''
        Check for known numbers that should have been redacted.
        '''
        assert '12,345' not in self.result
        assert '10,250' not in self.result
        assert '10,007' not in self.result

    def test_no_known_versions(self):
        '''
        Check for known versions that should have been removed.
        '''
        assert 'python 3' not in self.result
        assert '20.04' not in self.result

    def test_required_canary_numbers(self):
        '''
        Check for required numbers that should not be modified by filter.
        '''
        assert '2000' in self.result
        assert '500' in self.result
