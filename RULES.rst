Sanitization Rules
==================

The ultimate goal of ``CV Clean`` is to remove any information that could
introduce bias into the scoring process. Although we aim to remove as much
information as possible, it is neither realistic nor sensible to remove
everything, especially when an author deliberately shares private details.

This document aims to clarify:

  - What content **MUST** be removed
  - What content **Should** be removed
  - What content **Is Not** removed

Tokens
------

When content is removed, it is almost always replaced with a token that
provides hints about what was removed; in rare cases, content is removed
without leaving any trace.

The tokens left behind provide context that allows content to be scored,
without exposing identifying information.

**Hint Expansions:**

  - ``N`` is a four-character identifier that is maintained throughout processing
  - ``#`` is an integer (whole number)

Redacted Content
----------------

Many rules have some overlap with other rules, which causes rule order to have
significant impact on the final outcome. To help preserve predictability, rules
with high overlap (potential) have been put into similar groups.

  1. `PII and Protected Classes <#pii>`__
  2. `Organization Names (employers, volunteer, school) <#names>`__
  3. `Dates and Date Ranges (<5yr, >10yr) <#dates>`__
  4. `Specific Numbers and Versions <#numbers>`__

.. _pii:

PII and Protected Classes
-------------------------

**Personally Identifiable Information (PII)** is information that directly
identifies the author, such as a name or highly specific job title (Ex. "US
President #12" or "Sioux Falls City Treasurer" instead of "City Treasurer").
**Protected classes** are details that are legally forbidden from playing any
role in hiring decisions. These removals never include additional hints.

**Replaced with** ``[pii]``:

  - Names of People and Pets
  - Names of Internal Teams, Departments, and Projects
  - Locations
  - Presentation Titles
  - Ranking Phrase (Ex. "the nation's largest")
  - Phone Numbers, Mailing/Email/Website Addresses
  - Record Identifiers (Ex. Certificate ID)
  - Protected Classes:

    + Age, Race, Ethnicity, Ancestry, Color, National Origin
    + Sex, Sexual Orientation, Gender Identity, Gender Expression
    + Health Conditions, Genetic Information, Pregnancy, Childbirth, and Related Conditions
    + Disability Status, Disability-Related Information
    + Religion, Creed
    + Citizenship / Immigration Status
    + Marital Status, Familial Status
    + Military / Veteran Status, Military Service / Uniformed Service

**Removed entirely:**

  - Any sentence that describes the ``[pii]`` itself

**Not modified:**

  - Job Titles (Ex. "City Treasurer")
  - Names of Technology, Tools, Vendors
  - Certificates and Credentials
  - Standards, Regulations and Benchmarks
  - Descriptions of Internal Teams, Departments, and Projects
  - Work that involves a protected class (Ex. serving as a priest)

.. _names:

Organization Names
------------------

**Organizations** are given different replacements depending on their
relationship to the author and get a pseudo-random token.

**Organization Tags:**

  - ``[employer-<N>]``: Location of professional employment

    - A staffing agency and the client it placed the subject with are both employers

  - ``[altorg-<N>]``: Organizations that fall outside of employment history

    - Conference Names
    - Parent or sibling companies where work was not directly performed
    - Organizations the author volunteered at
    - Organizations the author coordinated with
    - Organization names that represent software are only redacted within sections

  - ``[school-<N>]``: Any educational institution
  - ``[product-<N>]``: Any product or service that identifies an employer

    - Product redaction is limited to localized sections

**Replaced with** ``[pii]``:

  - A self-description specific enough to name the organization (Ex. "the
    nation's largest not-for-profit long-term healthcare provider")

**Not modified:**

  - Third-party tools and software that explain work performed
  - General descriptions of what an organization does (Ex. "healthcare
    provider", "telepresence robots")

.. _dates:

Dates and Date Ranges
---------------------

All **Dates** are replaced with a tag that provides a "decay hint" of under
five or over ten years. **Date Ranges** are collapsed down to a month count,
including first and last month.

**Date Tags:**

  - ``[date-<decay>]``: a single date
  - ``[datespan<#>mo-<decay>]``: a date range

**Decay Hints:** ``decay`` is one of:

  - ``under5yr``: Ended less than 60 months before current date
  - ``over5yr``: Ended 60 to 119 months before current date
  - ``over10yr``: Ended 120 months or more before current date

**Important Assumptions:**

  - Years without a month are read as June (6) of that year
  - If a range ends before it starts, it is treated as one month
  - A four-digit number is a date when it is part of a range, follows a month
    name, follows "in", "since", "until" or "from", sits in an entry heading,
    or stands alone on a line just under one. Elsewhere it is a number, so
    "managed 2000 servers" stays a count

.. _numbers:

Versions and Specific Numbers
-----------------------------

Software, framework, and other **Version** numbers provide strong age indicators
and are removed entirely. All other numbers are reduced to two significant
digits, rounding halves up and preserving separators and only the decimal places
needed for those digits.

**Not modified:**

  - Numbers that are part of `Dates and Date Ranges <#dates>`__
