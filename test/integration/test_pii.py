'''
Tests that ensure organization PII is removed.
'''
import pytest
import re

# CV Heap
import filters.pii
from conftest import read


@pytest.mark.parametrize('cv', [
    'adler_quinn.md',
    'adler_sandie.md',
    'bearimy_janice.md',
    'bearimy_jeremy.md',
])
class TestPIIFilter:

    @pytest.fixture(autouse=True)
    def setup_result(self, cv):
        '''
        Send document through name filters and keep lowercase result.
        '''
        self.result = filters.pii.apply(read(cv)).lower()

    @pytest.mark.parametrize('known_name', [
        'bearimy', 'janice', 'jeremy', 'adler', 'sandie'])
    def test_no_known_person(self, known_name):
        '''
        Check for known people names that should have been removed.
        '''
        assert known_name not in self.result

    @pytest.mark.parametrize('known_phone', [
        '+55', '555-867', '5309'])
    def test_no_known_phone(self, known_phone):
        '''
        Check for known phone numbers that should have been removed.
        '''
        assert known_phone not in self.result

    @pytest.mark.parametrize('known_certid', [
        'xu2dh', '71c6ec7', 'credential.net', '816694cbff43'])
    def test_no_known_certificate_id(self, known_certid):
        '''
        Check for known certificat IDs that should have been removed.
        '''
        assert known_certid not in self.result

    @pytest.mark.parametrize('pronoun', [
        'she', 'her', 'hers', 'herself',
        'he', 'him', 'his', 'himself'])
    def test_no_pronouns(self, pronoun):
        '''
        Check for pronouns that should never appear.
        '''
        assert not re.search(rf'\b{pronoun}\b', self.result)

    def test_no_email(self):
        '''
        Check for any email address.
        '''
        email = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'
        assert not re.search(email, self.result)

    def test_no_zip(self):
        '''
        Check for any zip code appearing in address format.
        '''
        assert not re.search(r'(?:,\s*|\b[a-z]{2}\s+)[0-9]{5}\b', self.result)

    @pytest.mark.parametrize('state_name', [
        'alabama', 'alaska', 'arizona', 'arkansas', 'california', 'colorado',
        'connecticut', 'delaware', 'florida', 'georgia', 'hawaii', 'idaho',
        'illinois', 'indiana', 'kansas', 'kentucky', 'louisiana', 'vermont',
        'maine', 'maryland', 'massachusetts', 'michigan', 'minnesota', 'texas',
        'mississippi', 'missouri', 'montana', 'nebraska', 'nevada', 'new york',
        'new hampshire', 'new jersey', 'new mexico', 'north carolina', 'utah',
        'north dakota', 'ohio', 'oklahoma', 'oregon', 'pennsylvania', 'iowa',
        'rhode island', 'south carolina', 'south dakota', 'tennessee',
        'virginia', 'washington', 'west virginia', 'wisconsin', 'wyoming'])
    def test_no_state_name(self, state_name):
        '''
        Check for state names that should never appear.
        '''
        assert not re.search(rf'\b{state_name}\b', self.result)

    @pytest.mark.parametrize('state_abbreviation', [
        'al', 'ala\\.', 'ak', 'alaska', 'az', 'ariz\\.', 'ar', 'ark\\.',
        'ca', 'calif\\.', 'color\\.', 'ct', 'conn\\.', 'de', 'del\\.',
        'fl', 'fla\\.', 'ga', 'ga\\.', 'hi', 'hawaii', 'idaho', 'il', 'ill\\.',
        'ind\\.', 'ia', 'iowa', 'ks', 'kan\\.', 'ky', 'ky\\.', 'la', 'la\\.',
        'maine', 'md\\.', 'ma', 'mass\\.', 'mi', 'mich\\.', 'mn', 'minn\\.',
        'miss\\.', 'mo', 'mo\\.', 'mt', 'mont\\.', 'ne', 'neb\\.',
        'nv', 'nev\\.', 'nh', 'n\\.h\\.', 'nj', 'n\\.j\\.', 'nm', 'n\\.m\\.',
        'ny', 'n\\.y\\.', 'nc', 'n\\.c\\.', 'nd', 'n\\.d\\.', 'oh', 'ohio',
        'okla\\.', 'ore\\.', 'pa', 'pa\\.', 'ri', 'r\\.i\\.', 'sc', 's\\.c\\.',
        'sd', 's\\.dak\\.', 'tn', 'tenn\\.', 'tx', 'tex\\.', 'ut', 'utah',
        'vt', 'v\\.t\\.', 'va\\.', 'wa', 'wash\\.', 'wv', 'w\\.va\\.',
        'wi', 'wis\\.', 'wy', 'wyo\\.'])
    def test_no_state_abbreviation(self, state_abbreviation):
        '''
        Check for state abbreviations that should never appear.
        '''
        assert not re.search(
            rf'(?<!\w){state_abbreviation}(?!\w)', self.result)

    def test_no_urls(self):
        '''
        Check that website and profile URLs are removed.
        '''
        assert not re.search(r'https?://', self.result)
