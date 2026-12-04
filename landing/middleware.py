"""Site-wide HTTP hardening for www.seymy.com."""
from django.http import HttpResponseNotAllowed

# TRACE (and its legacy alias TRACK) echo the request back; no page needs them.
REJECTED_METHODS = frozenset({'TRACE', 'TRACK'})


class RejectTraceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method in REJECTED_METHODS:
            return HttpResponseNotAllowed(['GET', 'HEAD'])
        return self.get_response(request)
