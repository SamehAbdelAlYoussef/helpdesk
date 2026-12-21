# -*- coding: utf-8 -*-
# Cohort View — community edition (GPL-compatible community release)

{
    'name': 'Cohort View',
    'version': '19.0.1.1.0',
    'summary': 'Cohort analysis view for report screens',
    'category': 'Hidden',
    'depends': ['web'],
    'assets': {
        'web.assets_backend_lazy': [
            'web_cohort/static/src/**/*',
        ],
        'web.assets_unit_tests': [
            'web_cohort/static/tests/**/*.js',
        ],
    },
    'auto_install': True,
    'author': 'Community',
    'license': 'LGPL-3',
    'description': """
Cohort View
===========

Community edition cohort analysis view used by reporting screens.
""",
}
