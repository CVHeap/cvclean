'''
Tests that ensure numbers are converted correctly
'''
import pytest

# CV Heap
import filters.numbers


@pytest.mark.parametrize('test_number, expected', [
    ('0', '0'),
    ('0.002345', '0.0023'),
    ('0.045023', '0.045'),
    ('0.044723', '0.045'),
    ('0.045440', '0.045'),
    ('2.045440', '2.0'),
    ('12,345.08', '12,000'),
    ('12,400', '12,000'),
    ('11,800', '12,000'),
    ('125', '130'),
    ('170', '170'),
    ('17', '17'),
    ('7', '7'),  # 7.0
    ('1,234,567', '1,200,000'),
    ('12,345', '12,000'),
    ('9,876', '9,900'),
    ('0.009876', '0.0099'),
    ('0.0008765', '0.00088'),
    ('-12,345', '-12,000'),
    ('87.654', '88'),
    ('2.05', '2.1'),
    ('0.000125', '0.00013'),
    ('1,250', '1,300'),
    ('996,000', '1,000,000'),
])
def test_number_conversion(mock_date, test_number, expected):
    '''
    Ensure numbers are calculated according to spec.
    '''
    assert filters.numbers.redact_number(test_number) == expected


@pytest.mark.parametrize('tagged', [
    'basic [datespan192mo-under5yr] check',
    'certified [date-over5yr] and [date-over10yr]',
    'worked at [employer-Qn9z] and [altorg-PSuX]',
    'studied at [school-4zZ7]',
    'built [product-UNET]',
    # Both 9220 and 5392 occur in the 'reset' sequence.
    'worked at [employer-9220]',
])
def test_tokens_ignored(tagged):
    '''
    Ensure numbers inside date and organization tags are not modified.
    '''
    assert filters.numbers.apply(tagged) == tagged


@pytest.mark.parametrize('text, expected', [
    ('Migrated scripts to Python 3.', 'Migrated scripts to Python.'),
    ('Maintained Python 3.11.4 services.', 'Maintained Python services.'),
    ('Built Ubuntu 20.04 VM templates.', 'Built Ubuntu VM templates.'),
    ('Deployed agent v2.4.1 in production.', 'Deployed agent in production.'),
    ('Used Django 4.2.11, then upgraded to Django 5.0.',
     'Used Django, then upgraded to Django.'),
    ('Migrated reporting to SQL Server 2019.',
     'Migrated reporting to SQL Server.'),
    ('Upgraded PostgreSQL 16.2 and Node.js v22.1.0.',
     'Upgraded PostgreSQL and Node.js.'),
])
def test_versions_removed(text, expected):
    '''
    Ensure software and framework version numbers are removed completely.
    '''
    assert filters.numbers.apply(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('Enforced CIS Level 2 over IPv4 and IPv6 with NTLMv2.',
     'Enforced CIS Level 2 over IPv4 and IPv6 with NTLMv2.'),
    ('Implemented NTLMv2 on fleet of 12,807 servers.',
     'Implemented NTLMv2 on fleet of 13,000 servers.'),
    ('Conducted DSM-5 workshop to help teachers reach problem students.',
     'Conducted DSM-5 workshop to help teachers reach problem students.'),
    ('Led the ISO 27001 audit for 1,234 servers.',
     'Led the ISO 27001 audit for 1,200 servers.'),
    ('Managed 1987 servers.', 'Managed 2000 servers.'),
    ('Cut page load time by 36.5%.', 'Cut page load time by 37%.'),
    ('[school-5392] handled 5392 cases '
     'in [datespan119mo-over5yr].',
     '[school-5392] handled 5400 cases in [datespan119mo-over5yr].'),
    ('Cut delays from 20.04 seconds to 0.004327 seconds.',
     'Cut delays from 20 seconds to 0.0043 seconds.'),
    ('Ran Ubuntu 22.04 and Python on 1234 hosts.',
     'Ran Ubuntu and Python on 1200 hosts.'),
    ('Migrated 996,000 records to Python 3.12.2 on 1234 hosts.',
     'Migrated 1,000,000 records to Python on 1200 hosts.'),
    ('| Runtime | Python 3.11 | 9,876 requests |',
     '| Runtime | Python | 9,900 requests |'),
    ('Changed allocation by -1234 before upgrading to Ubuntu 22.04.',
     'Changed allocation by -1200 before upgrading to Ubuntu.'),
    ('Deployed v2.4.1 to 1,234 servers.', 'Deployed to 1,200 servers.'),
])
def test_standards_and_counts_in_text(text, expected):
    '''
    Ensure standards stay untouched while counts are rounded in context.
    '''
    assert filters.numbers.apply(text) == expected
