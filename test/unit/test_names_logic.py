'''
Tests that ensure organization names are redacted correctly
'''
import pytest

# CV Heap
import filters.names
import unique_id


@pytest.mark.parametrize('phrase, expected', [
    ('Worked at Tarvell Logistics as a dispatcher.',
     'Worked at [employer-Qn9z] as a dispatcher.'),
    ('Volunteered at Tarvell Logistics on weekends.',
     'Volunteered at [altorg-Qn9z] on weekends.'),
    ('Volunteered for Tarvell Logistics on weekends.',
     'Volunteered for [altorg-Qn9z] on weekends.'),
    ('Coordinated freight audits with Brindle Analytics.',
     'Coordinated freight audits with [altorg-Qn9z].'),
    ('Gave a talk at RouteCon, a logistics conference.',
     'Gave a talk at [altorg-Qn9z], a logistics conference.'),
    ('Studied supply chain management at Quillmont College.',
     'Studied supply chain management at [school-Qn9z].'),
    ('Worked at Ëlvuron-Kyrré Transit.', 'Worked at [employer-Qn9z].'),
    ('[pii] hired me at Tarvell Logistics.',
     '[pii] hired me at [employer-Qn9z].'),
    ('Worked at Corvane Health, the [pii] healthcare provider.',
     'Worked at [employer-Qn9z], the [pii] healthcare provider.'),
    ('Built telepresence robots at Corvane Health.',
     'Built telepresence robots at [employer-Qn9z].'),
    ('Built reports at Tarvell Logistics in Power BI and SQL Server.',
     'Built reports at [employer-Qn9z] in Power BI and SQL Server.'),
    ('### Analyst at Quenvara Transit', '### Analyst at [employer-Qn9z]'),
])
def test_organization_tags(phrase, expected):
    '''
    Check the role tag and ensure one organization uses one ID.
    '''
    # The seed 'reset' gives Qn9z, PSuX, uMc4, then ZEgl.
    unique_id.seed('reset')
    assert filters.names.apply(phrase) == expected
    # Check for extra draws even when the visible ID is correct.
    assert unique_id.new(4) == 'PSuX'


@pytest.mark.parametrize('phrase, expected, next_uuid', [
    ('Left Tarvell Logistics, then rejoined Tarvell Logistics.',
     'Left [employer-Qn9z], then rejoined [employer-Qn9z].', 'PSuX'),
    ('Worked at Quenvara Transit.\n\n## Projects\n\n'
     'Automated billing at Quenvara Transit.',
     'Worked at [employer-Qn9z].\n\n## Projects\n\n'
     'Automated billing at [employer-Qn9z].', 'PSuX'),
    ('Draevix Staffing placed me at Corvane Health as a contract analyst.',
     '[employer-Qn9z] placed me at [employer-PSuX] as a contract analyst.',
     'uMc4'),
    ('Worked at Tarvell Logistics, a subsidiary of Pellridge Group.',
     'Worked at [employer-Qn9z], a subsidiary of [altorg-PSuX].', 'uMc4'),
    ('Worked at Tarvell Logistics, a sister company of Pellridge Freight.',
     'Worked at [employer-Qn9z], a sister company of [altorg-PSuX].', 'uMc4'),
    ('Left Tarvell Logistics to study at Quillmont College, then rejoined '
     'Tarvell Logistics.',
     'Left [employer-Qn9z] to study at [school-PSuX], then rejoined '
     '[employer-Qn9z].',
     'uMc4'),
    ('## Education\n\nBSc at Quillmont College\n\n'
     '## Experience\n\nWorked at Tarvell Logistics.',
     '## Education\n\nBSc at [school-Qn9z]\n\n'
     '## Experience\n\nWorked at [employer-PSuX].', 'uMc4'),
    ('Worked at Velqora Freight, then worked at Velqora Robotics. '
     'Worked at Quenvara Transit, then rejoined Velqora Freight.',
     'Worked at [employer-Qn9z], then worked at [employer-PSuX]. '
     'Worked at [employer-uMc4], then rejoined [employer-Qn9z].', 'ZEgl'),
    ('BSc at Quillmont College\nMSc at Quillmont College',
     'BSc at [school-Qn9z]\nMSc at [school-Qn9z]', 'PSuX'),
])
def test_organization_ids(phrase, expected, next_uuid):
    '''
    Ensure each organization gets one ID in order of first appearance.
    '''
    unique_id.seed('reset')
    assert filters.names.apply(phrase) == expected
    assert unique_id.new(4) == next_uuid


def test_ids_follow_seed():
    '''
    Check the same employer's ID with a second seed.
    '''
    # The test data README uses 1234 as the seed.
    unique_id.seed(1234)
    result = filters.names.apply(
        'Worked at Tarvell Logistics as a dispatcher.')
    assert result == 'Worked at [employer-7Ba4] as a dispatcher.'
    assert unique_id.new(4) == '6KPf'


def test_product_in_employer_section():
    '''
    Ensure the product is tagged only in the employer's section.
    '''
    unique_id.seed('reset')
    result = filters.names.apply(
        '## Skills\n\nRouteDesk, Excel\n\n'
        '## Experience\n\n### Tarvell Logistics\n\n'
        "Built RouteDesk, the company's own dispatch app.\n\n"
        'Trained dispatchers on RouteDesk.\n\n'
        '## Certifications\n\nRouteDesk Administrator')
    assert result == (
        '## Skills\n\nRouteDesk, Excel\n\n'
        '## Experience\n\n### [employer-Qn9z]\n\n'
        "Built [product-PSuX], the company's own dispatch app.\n\n"
        'Trained dispatchers on [product-PSuX].\n\n'
        '## Certifications\n\nRouteDesk Administrator')
    assert unique_id.new(4) == 'uMc4'


def test_software_organization_in_volunteer_section():
    '''
    Check that only the volunteer section tags the software organization.
    '''
    unique_id.seed('reset')
    result = filters.names.apply(
        '## Skills\n\nWexlow, Excel\n\n'
        '## Community\n\n### Wexlow\n\n'
        'Joined Wexlow as a volunteer maintainer.\n\n'
        '## Certifications\n\nWexlow Administrator')
    assert result == (
        '## Skills\n\nWexlow, Excel\n\n'
        '## Community\n\n### [altorg-Qn9z]\n\n'
        'Joined [altorg-Qn9z] as a volunteer maintainer.\n\n'
        '## Certifications\n\nWexlow Administrator')
    assert unique_id.new(4) == 'PSuX'


@pytest.mark.parametrize('phrase', [
    'Promoted to Senior Dispatcher.',
    'Wrote dispatch scripts in Python for SQL Server.',
    'Supported a regional healthcare provider.',
    'Built a team to support a logistics conference.',
    'Created a dispatch app for [pii].',
])
def test_non_names_preserved(phrase):
    '''
    Ensure titles, tools and descriptions stay unchanged and use no IDs.
    '''
    unique_id.seed('reset')
    assert filters.names.apply(phrase) == phrase
    assert unique_id.new(4) == 'Qn9z'
