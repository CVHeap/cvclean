'''
Ensure full document with all filters applied winds up fully redacted.
'''
import pytest

# CV Heap
import unique_id
from __init__ import apply_filters
from conftest import read


@pytest.mark.parametrize('original, cleaned, next_uuid', [
    ('adler_quinn.md', 'adler_clean.md', 'KJYm'),
    ('adler_sandie.md', 'adler_clean.md', 'KJYm'),
    ('bearimy_janice.md', 'bearimy_clean.md', 'OR5s'),
    ('bearimy_jeremy.md', 'bearimy_clean.md', 'OR5s'),
])
class TestEveryFilter:

    @pytest.fixture(autouse=True)
    def setup_result(self, mock_date, original, cleaned, next_uuid):
        '''
        Send document through date filters and keep result.
        '''
        unique_id.seed('reset')
        self.result = apply_filters(read(original))

    def test_cleaned_document(self, cleaned):
        '''
        Verify correct result after all filters were applied.
        '''
        assert self.result == read(cleaned)

    def test_name_id_reuse(self, next_uuid):
        '''
        Ensure next uuid matches expected value.
        '''
        assert unique_id.new(4) == next_uuid


def test_bearimy_variants_consume_identical_ids(mock_date):
    '''
    Ensure Janice and Jeremy inputs yield identical output and PRNG state.
    '''
    unique_id.seed('reset')
    janice = apply_filters(read('bearimy_janice.md'))
    janice_next = unique_id.new(4)

    unique_id.seed('reset')
    jeremy = apply_filters(read('bearimy_jeremy.md'))
    jeremy_next = unique_id.new(4)

    assert janice == jeremy
    assert janice_next == jeremy_next
