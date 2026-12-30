# Django Software Foundation — Issue tracker themes

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Make Django’s tracker visually consistent across lists, tickets and forms with a light, dark or system preference.

**Here:** Theme resolver and CSS variables for two palettes.

**Not covered:** No Trac deployment or complete accessibility audit.

**Upstream context:** [django/code.djangoproject.com](https://github.com/django/code.djangoproject.com) (repository; BSD-3-Clause). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 07
python3 labs/django-software-foundation/07-theme/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

Open [preview.html](preview.html) locally for the theme switch.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/Django%20Software%20Foundation/Accepted/Unified%20Dark%20Mode%20and%20UI%20Consistency%20for%20Django%20Issue%20Tracker_kehach07.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
