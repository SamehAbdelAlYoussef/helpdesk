# -*- coding: utf-8 -*-
# Helpdesk — community edition (GPL-compatible community release)

{
    'name': 'Helpdesk Pro',
    'version': '19.0.1.7.0',
    'category': 'Services/Helpdesk',
    'sequence': 110,
    'summary': 'Customer support ticketing: track, prioritize, and resolve tickets',
    'website': '',
    'author': 'Community',
    'license': 'LGPL-3',
    'depends': [
        'base_setup',
        'mail',
        'utm',
        'rating',
        'web_tour',
        'web_cohort',
        'resource',
        'portal',
        'digest',
    ],
    'description': """
Helpdesk — Customer Support & Ticketing
=======================================

Community edition helpdesk application to manage customer support requests.

Features:

    - Organize tickets into a customizable pipeline of stages.
    - Classify tickets with priorities, tags, teams and customers.
    - Collaborate with your team using the chatter and scheduled activities.
    - Monitor your activity with a dedicated overview dashboard.
    - Analyze tickets with graph, pivot and cohort reports.
    - Create tickets automatically from incoming emails via mail aliases.
    - Define Service Level Agreements (SLAs) with deadlines and escalation.
    - Collect customer feedback with ticket ratings.
    - Give customers portal access to follow their own tickets.

    """,
    'data': [
        'security/helpdesk_security.xml',
        'security/ir.model.access.csv',
        'data/digest_data.xml',
        'data/mail_message_subtype_data.xml',
        'data/mail_template_data.xml',
        'data/helpdesk_data.xml',
        'data/ir_cron_data.xml',
        'data/ir_sequence_data.xml',
        'data/helpdesk_tour.xml',
        'views/helpdesk_ticket_views.xml',
        'report/helpdesk_ticket_analysis_views.xml',
        'report/helpdesk_sla_report_analysis_views.xml',
        'views/helpdesk_tag_views.xml',
        'views/helpdesk_tag_assignment_views.xml',
        'views/helpdesk_stage_views.xml',
        'views/helpdesk_sla_views.xml',
        'views/helpdesk_team_views.xml',
        'views/digest_views.xml',
        'views/helpdesk_portal_templates.xml',
        'views/rating_rating_views.xml',
        'views/res_partner_views.xml',
        'views/mail_activity_views.xml',
        'views/helpdesk_templates.xml',
        'views/helpdesk_menus.xml',
        'wizard/helpdesk_stage_delete_views.xml',
    ],
    'demo': ['data/helpdesk_demo.xml'],
    'application': True,
    'post_init_hook': '_create_helpdesk_team',
    'assets': {
        'web.assets_backend': [
            'helpdesk/static/src/scss/helpdesk.scss',
            'helpdesk/static/src/css/portal_helpdesk.css',
            'helpdesk/static/src/components/**/*',
            'helpdesk/static/src/views/**/*',
            'helpdesk/static/src/js/tours/helpdesk.js',
            ('remove', 'helpdesk/static/src/views/helpdesk_ticket_analysis_renderer_mixin.js'),
            ('remove', 'helpdesk/static/src/views/helpdesk_ticket_analysis_cohort/**'),
            ('remove', 'helpdesk/static/src/views/helpdesk_ticket_analysis_graph/**'),
            ('remove', 'helpdesk/static/src/views/helpdesk_ticket_analysis_pivot/**'),
        ],
        'web.assets_backend_lazy': [
            'helpdesk/static/src/views/helpdesk_ticket_analysis_renderer_mixin.js',
            'helpdesk/static/src/views/helpdesk_ticket_analysis_cohort/**',
            'helpdesk/static/src/views/helpdesk_ticket_analysis_graph/**',
            'helpdesk/static/src/views/helpdesk_ticket_analysis_pivot/**',
        ],
        'web.assets_unit_tests': [
            'helpdesk/static/tests/**/*',
        ],
        'web.assets_tests': [
            'helpdesk/static/tests/tours/**/*',
        ],
    }
}
