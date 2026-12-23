"""
Public surface of www.seymy.com.

The only views reachable on the public site. None of them touches the database,
the session store, Stripe or the retired MVP funnel in ``views.py``.
"""
from django.conf import settings
from django.http import HttpResponseGone
from django.shortcuts import redirect, render
from django.template.loader import render_to_string

from .demo_estimate import TALK_ESTIMATE_CONTEXT
from .download import PILOT_NOTE, download_cta
from .pricing import pricing_context


def home(request):
    """The V1.1 landing page (static content, no database)."""
    return render(
        request,
        'landing/index.html',
        {
            'download': download_cta(),
            'pilot_note': PILOT_NOTE,
            'pricing_published': bool(getattr(settings, 'SITE_PRICING_PUBLISHED', False)),
            # No amount reaches the template unless pricing is published.
            **(pricing_context() if getattr(settings, 'SITE_PRICING_PUBLISHED', False) else {}),
            'talk_estimate_document_html': render_to_string(
                'landing/partials/estimate_document.html',
                TALK_ESTIMATE_CONTEXT,
                request=request,
            ),
        },
    )


def _legal_context(page):
    return {
        'page': page,
        # One setting for both pages: the effective date shown on Privacy and Terms.
        'legal_effective_date': (getattr(settings, 'SITE_LEGAL_EFFECTIVE_DATE', '') or '').strip(),
    }


def privacy(request):
    return render(request, 'landing/legal/privacy.html', _legal_context('privacy'))


def terms(request):
    return render(request, 'landing/legal/terms.html', _legal_context('terms'))


def sms_test_consent(request):
    """The blank paper consent form of the internal SMS testing program.

    Read-only: no form, no data collection. The PNG and PDF are static files
    served from public_root/assets/.
    """
    return render(request, 'landing/legal/sms_test_consent.html', {'page': 'sms-test-consent'})


def retired_funnel(request):
    """Old ``/start/…`` CTA targets: send visitors back to the home page."""
    return redirect('home')


def retired_customer_link(request):
    """Old ``/e/<token>/…`` customer links: gone, without looking anything up."""
    return HttpResponseGone(render_to_string('landing/retired_link.html', request=request))
