'''
Tests that ensure PII is redacted correctly
'''
import pytest

# CV Heap
import filters.pii


def test_year_counts_removed():
    '''
    Ensure time-based references that expose age are removed.
    '''
    sample = filters.pii.apply('I participated in on-call shifts for 20 years')
    assert 'on-call' in sample
    assert 'years' not in sample
    assert '20' not in sample


@pytest.mark.parametrize('phrase, expected', [
    ('Worked with Jordan Patel on APIs.', 'Worked with [pii] on APIs.'),
    ('Adopted a rescue dog named Barnaby.',
     'Adopted a rescue dog named [pii].'),
    ('Served as Sioux Falls City Treasurer.', 'Served as [pii].'),
    ('Advised US President #12 on policy.', 'Advised [pii] on policy.'),
    ('Joined the Database Operations team.', 'Joined the [pii] team.'),
    ('Led Project Apollo migration.', 'Led [pii] migration.'),
    ('Based in Austin, TX for support.', 'Based in [pii] for support.'),
    ('Presented From Server Chaos to Order.', 'Presented [pii].'),
    ("Worked at the nation's largest healthcare provider.",
     'Worked at the [pii] healthcare provider.'),
    ('Call +1 555-867-5309 for support.', 'Call [pii] for support.'),
    ('Email jane@example.com for details.', 'Email [pii] for details.'),
    ('Mail 123 Main St, Austin, TX 78701.', 'Mail [pii].'),
    ('Ships from Austin TX 78701.', 'Ships from [pii].'),
    ('See https://personal-url.tld/cv for details.',
     'See [pii] for details.'),
    ('Certificate ID 71C6EC7.', 'Certificate ID [pii].'),
    ('Provided MS Office training in Jackson, MS.',
     'Provided MS Office training in [pii].'),
    ('Sent alerts to ops+night@quenvex.example after each release.',
     'Sent alerts to [pii] after each release.'),
    ('Contact üx@demo.example or rules@demo.example for logs.',
     'Contact [pii] or [pii] for logs.'),
    ('Call (202) 555-0147 or 202.555.0176 for help.',
     'Call [pii] or [pii] for help.'),
    ('For support, use 202-555-0146 after hours.',
     'For support, use [pii] after hours.'),
    ('See www.quenvex.example/work for a demo.', 'See [pii] for a demo.'),
    ('Mail 14 Yavren Way, Volquay,TX 78701-0199.', 'Mail [pii].'),
    ('Reviewed logs with Nivéqi O’Vellquor.',
     'Reviewed logs with [pii].'),
    ('Launched the Financial Planning department.',
     'Launched the [pii] department.'),
    ('Received certificate ID QX-738-UV and trained staff.',
     'Received certificate ID [pii] and trained staff.'),
    ('Led Project Quenro and Project Vyrlin in parallel.',
     'Led [pii] and [pii] in parallel.'),
])
def test_pii_replaced_with_token(phrase, expected):
    '''
    Check that inline PII categories are replaced with [pii].
    '''
    assert filters.pii.apply(phrase) == expected


@pytest.mark.parametrize('phrase, expected', [
    ('I am married to a physician who does brain surgery.', ''),
    ('My name is Janice Bearimy.', ''),
    ('My name is Janice Bearimy. Maintained Linux servers.',
     'Maintained Linux servers.'),
    ('I live in Phoenix, AZ. Automated cloud deployments.',
     'Automated cloud deployments.'),
    ('My email address is jane@example.com. Built REST APIs.',
     'Built REST APIs.'),
    ('Built APIs. I use a wheelchair. Mentored junior engineers.',
     'Built APIs. Mentored junior engineers.'),
    ('I have type 1 diabetes. Hardened production clusters.',
     'Hardened production clusters.'),
    ('I am an observant Muslim and US citizen. Managed incident response.',
     'Managed incident response.'),
    ('I am a proud parent of three; I make time to lead database migrations.',
     'I make time to lead database migrations.'),
    ('I begin meetings with a short prayer in remembrance of addicts', ''),
    ('When I immigrated from Spain, I spent free time building REST APIs.',
     '[pii], I spent free time building REST APIs.'),
    ('I served four years in the Marines, writing firmware.',
     '[pii], writing firmware.'),
    ('While serving in the military, I wrote interesting firmware.',
     '[pii], I wrote interesting firmware.'),
    ('My native language is Spanish. Authored technical docs.',
     'My native language is Spanish. Authored technical docs.'),
    ('I am a U.S. citizen. Built REST APIs.', 'Built REST APIs.'),
    ('Maintained Linux servers. I am a practicing Buddhist.',
     'Maintained Linux servers.'),
    ('I carry a BRCA1 gene mutation. Led security audits.',
     'Led security audits.'),
    ('Born in 1985. Led security audits.', 'Led security audits.'),
    ('I am of Irish ancestry. Wrote a migration guide.',
     'Wrote a migration guide.'),
    ('I am pregnant. Led the release.', 'Led the release.'),
    ('I am a permanent resident. Ran backups.', 'Ran backups.'),
    ('I am a veteran. Ran backups.', 'Ran backups.'),
])
def test_pii_sentence_removed_or_replaced(phrase, expected):
    '''
    Ensure sentences describing PII are removed or reduced to [pii].
    '''
    assert filters.pii.apply(phrase) == expected


@pytest.mark.parametrize('phrase, expected', [
    ('As an Asian woman, I mentor other asian women',
     '[pii], I mentor other [pii] women'),
    ('While on maternity leave, my favorite hobby became math',
     '[pii], my favorite hobby became math'),
    ('As a veteran of military affairs, I respect the law',
     '[pii], I respect the law'),
    ('As a person of color, I respect the law',
     '[pii], I respect the law'),
    ('As a woman in the military, I respect the law',
     '[pii], I respect the law'),
    ('As a gay non-binary developer, I value clean code',
     '[pii], I value clean code'),
    ('As a transgender woman, I advocate for inclusion',
     '[pii], I advocate for inclusion'),
    ('I am 52 years old Linux maintainer.',
     '[pii] Linux maintainer.'),
    ('I am an African American maintainer of Linux.',
     '[pii] maintainer of Linux.'),
])
def test_remove_protected(phrase, expected):
    '''
    Check filtering replaces protected class disclosures while keeping context.
    '''
    assert filters.pii.apply(phrase) == expected


@pytest.mark.parametrize('phrase, safe', [
    ('While on maternity leave, my favorite hobby became math', 'math'),
    ('While working in a maternity ward, I did much cleaning', 'maternity'),
    ('Built logistics software for military supply chains.', 'military'),
])
def test_similar_to_protected(phrase, safe):
    '''
    Check filtering on phrases that look similar to protected classes.
    '''
    assert safe in filters.pii.apply(phrase)


@pytest.mark.parametrize('phrase', [
    'Served as City Treasurer for five terms.',
    'Automated deployments with Ansible, Docker, and Python.',
    'Earned SaltStack Certified Engineer credential.',
    'Enforced HIPAA and CIS Level 2 compliance.',
    'Managed team responsible for high-availability database backups.',
    'Languages: English, Spanish, French.',
    'Served as a priest at a local parish.',
    'Built ADA accessibility tooling for wheelchair users.',
    'Administered veterans benefits portals.',
    'Fixed a race condition in the job scheduler.',
    'Rotated the root CA certificate and built AR overlays.',
    # Reuse the sample phone fragments to catch redaction of a rate or port.
    'Measured +55% throughput on port 5309.',
    'Routed requests to 30000 stores.',
    'Designed accessible workstations for pregnant employees.',
    'Maintained the scheduling system for a maternity ward.',
    'Renamed the department responsible for payroll.',
    'I am a database administrator. Ran backups.',
])
def test_non_pii_preserved(phrase):
    '''
    Check that non-identifying categories in RULES.rst are not modified.
    '''
    assert filters.pii.apply(phrase) == phrase
