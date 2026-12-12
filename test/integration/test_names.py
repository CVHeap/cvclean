'''
Tests that ensure organization names are removed.
'''
import pytest

# CV Heap
import filters.names
import unique_id
from conftest import read


@pytest.mark.parametrize('cv', [
    'adler_quinn.md',
    'adler_sandie.md',
    'bearimy_janice.md',
    'bearimy_jeremy.md',
])
class TestNameFilter:

    @pytest.fixture(autouse=True)
    def setup_result(self, cv):
        '''
        Send document through name filters and keep lowercase result.
        '''
        unique_id.seed('reset')
        self.result = filters.names.apply(read(cv)).lower()

    def test_no_known_org(self):
        '''
        Check for known org names that should have been removed.
        '''
        assert 'samaritan society' not in self.result
