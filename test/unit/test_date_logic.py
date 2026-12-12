'''
Tests that ensure dates and datespans are converted correctly
'''
import pytest

# CV Heap
import filters.dates


@pytest.mark.parametrize('test_datespan, expected', [
    ('February 2021 to Present', 'datespan72mo-under5yr'),
    ('January 2027 to Present', 'datespan1mo-under5yr'),
    ('June 2023 to June 2023', 'datespan1mo-under5yr'),
    ('February 2021 to February 2022', 'datespan13mo-under5yr'),
    ('February 2021 to January 2022', 'datespan12mo-over5yr'),
    ('February 2016 to February 2017', 'datespan13mo-over5yr'),
    ('February 2016 to January 2017', 'datespan12mo-over10yr'),
    ('July 2015 – June 2020', 'datespan60mo-over5yr'),
    ('Apr 2019 – Apr 2021', 'datespan25mo-over5yr'),
    ('2020 – 2022', 'datespan25mo-under5yr'),
    ('2015 – 2016', 'datespan13mo-over10yr'),
    ('March 2022 – 2023', 'datespan16mo-under5yr'),
    ('2022 – January 2023', 'datespan8mo-under5yr'),
    ('January 2023 – 2023', 'datespan6mo-under5yr'),
    ('October 2023 – 2023', 'datespan1mo-under5yr'),
    ('February 2021 - February 2022', 'datespan13mo-under5yr'),
    # Use June for the missing month. "Present" is January 2027.
    ('2020 – Present', 'datespan80mo-under5yr'),
])
def test_datespan_conversion(mock_date, test_datespan, expected):
    '''
    Ensure datespans are calculated according to spec.
    '''
    assert filters.dates.redact_datespan(test_datespan) == expected


@pytest.mark.parametrize('test_date, expected', [
    ('Present', 'date-under5yr'),
    ('February 2022', 'date-under5yr'),
    ('January 2022', 'date-over5yr'),
    ('February 2017', 'date-over5yr'),
    ('January 2017', 'date-over10yr'),
    ('Mar 2015', 'date-over10yr'),
    ('2022', 'date-under5yr'),
    ('2021', 'date-over5yr'),
    ('2017', 'date-over5yr'),
    ('2016', 'date-over10yr'),
])
def test_date_conversion(mock_date, test_date, expected):
    '''
    Ensure lone dates are calculated according to spec.
    '''
    assert filters.dates.redact_date(test_date) == expected


@pytest.mark.parametrize('text, expected', [
    ('Built tools 2020 – 2022.', 'Built tools [datespan25mo-under5yr].'),
    ('Released in March 2015.', 'Released in [date-over10yr].'),
    ('Certified in 2015.', 'Certified in [date-over10yr].'),
    ('Maintained since 2022.', 'Maintained since [date-under5yr].'),
    ('Supported until 2021.', 'Supported until [date-over5yr].'),
    ('Active from 2016.', 'Active from [date-over10yr].'),
    ('### SaltConf Talk, 2015', '### SaltConf Talk, [date-over10yr]'),
    ('### SaltConf Talk\n\n2015\n\nPresented findings.',
     '### SaltConf Talk\n\n[date-over10yr]\n\nPresented findings.'),
    ('Started March 15, 2020.', 'Started [date-over5yr].'),
    ('Started 15 March 2020.', 'Started [date-over5yr].'),
    ('Started 2020-03-15.', 'Started [date-over5yr].'),
    ('Built tools 2016 – 2020.', 'Built tools [datespan49mo-over5yr].'),
    ('### Dispatcher, March 2019 – Present',
     '### Dispatcher, [datespan95mo-under5yr]'),
    ('### Engineer, Jan. 2020 – Dec. 2020',
     '### Engineer, [datespan12mo-over5yr]'),
    ('Released in Sept. 2019.', 'Released in [date-over5yr].'),
    ('Joined March 2015 and left in 2021.',
     'Joined [date-over10yr] and left in [date-over5yr].'),
    ('Reports may include data from May 2022.',
     'Reports may include data from [date-under5yr].'),
    # The 'reset' seed can produce a year-shaped ID.
    ('### Analyst, [employer-2015], 2015',
     '### Analyst, [employer-2015], [date-over10yr]'),
    ('| Role | Feb 2021 – Jan 2022 |', '| Role | [datespan12mo-over5yr] |'),
    ('Role: 2019—2022', 'Role: [datespan37mo-under5yr]'),
    ('Role: 2025 – 2023', 'Role: [datespan1mo-under5yr]'),
    ('Worked June\u00a02020 to July\u00a02020.',
     'Worked [datespan2mo-over5yr].'),
    ('### Analyst\n2021\n\nManaged 2021 systems.',
     '### Analyst\n[date-over5yr]\n\nManaged 2021 systems.'),
    ('Since 2018, scaled to 2018 nodes in 2025.',
     'Since [date-over5yr], scaled to 2018 nodes in [date-under5yr].'),
    ('Contract: 2022-02-01 to 2022-06-30.',
     'Contract: [datespan5mo-under5yr].'),
])
def test_date_contexts(mock_date, text, expected):
    '''
    Ensure dates and four-digit years become tags only in date contexts.
    '''
    assert filters.dates.apply(text) == expected


@pytest.mark.parametrize('text', [
    'Managed 2000 servers across three regions.',
    'Saved $1500 per incident on hardware replacements.',
    'Configured firewall rules for port 8080.',
    # The numbers filter removes the SQL Server version later.
    'Maintained SQL Server 2019 for a team of 12.',
])
def test_non_date_four_digit_numbers_preserved(mock_date, text):
    '''
    Ensure four-digit numbers outside date contexts are not modified.
    '''
    assert filters.dates.apply(text) == text
