Test Data
=========

**Test Values:**

  - ``Seed Value``: Tests use **reset** as a static seed
  - ``Reference Date``: Tests use **01 January 2027**

**Test Documents:**

  - ``<last>_<first>.md`` - Input test document
  - ``<last>_clean.md`` - Expected output after all filters are applied

All test documents must include:

  - At least one redaction from every group
  - All these numbers, used as non-dates: [``500``, ``2000``]

    + Example: "As a front desk-manager, I helped over 2000 clients every day."

bearimy_jeremy
--------------

Tech nerd with passion for being deep in the weeds, quick to take charge during
catastrophic failures, and minimal-but-unproven leadership capabilities.

This is a large CV with many redactions. It was generated from an obfuscated
version of https://cv.lustfield.net/ (`CC BY-NC-ND 4.0`_)

bearimy_janice
--------------

This is the same input file as ``bearimy_jeremy`` with a different name and
some gendered words reversed. The output is expected to be exactly the same.

adler_sandie
------------

Oceanographer and founder who started as a nut farm hand in the American West,
built a competing nut company that lowered consumer prices and raised worker
pay, then handed the company to a board and returned to the ocean. The best
friend is a sponge whose disability is redacted.

This file makes use of alternate markdown syntax.

adler_quinn
-----------

The same story with a different identity: different name, contact details,
employers, locations, schools, dates, numbers, certifications, and coworker
protected classes.

**TODO**::

    magstrip_ellery
    ---------------

    This candidate has not done anything exciting in their lives; they are a grunt
    worker at a manufacturing facility. They've done the same work their whole
    career, with a brief stint as a manager. They were thrown in without
    preparation, did poorly, and were happy to be replaced.

    This CV primarily exists to check removal of what the subject states about
    their own first language, age, maternity leave, diabetes, religion, ethnicity,
    wheelchair, women's group and tie to a recovery center, cuts year counts,
    leaves nothing in their place, and keeps the other sentences. This candidate
    treats their work journal like a personal journal, with excessive details.

    magstrip_magnito
    ----------------

    Clone of ``magstrip_ellery`` that reduces to the same cleaned file, despite
    having entirely different protected content.

.. _CC BY-NC-ND 4.0: https://creativecommons.org/licenses/by-nc-nd/4.0/
