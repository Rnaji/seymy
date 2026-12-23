"""
Single source of the commercial amounts shown on the public site.

Decision PO 2026-12-23 (positionnement et tarification). Amounts are USD and
are the amounts actually billed. Nothing else in the site code or templates
may hard-code a price: the templates read this module through ``pricing_context``.
Changing a price here is the only edit needed (tests derive their expectations
from it too).
"""

FOUNDING_MONTHLY = 99
FOUNDING_ANNUAL = 990    # Founding 50 annual: 2 months free
MONTHLY = 179
QUARTERLY = 477          # billed every quarter
ANNUAL = 1668            # billed every year
EXTRA_USER_MONTHLY = 49  # identical on every plan; x3 per quarter, x12 per year

OWNER_MINUTES = 300           # per Workspace, per month, shared across the team
EXTRA_USER_MINUTES = 100      # added per billed additional user, per month
MINUTES_EXAMPLE_USERS = (0, 1, 2, 4)  # additional users shown as examples


def money(amount: int) -> str:
    return f'${amount:,}'


def pricing_context() -> dict:
    quarterly_monthly = QUARTERLY // 3
    annual_monthly = ANNUAL // 12
    plans = [
        {'key': 'founding', 'name': 'Founding 50', 'note': 'By selection',
         'monthly_eq': money(FOUNDING_MONTHLY), 'billed': f'{money(FOUNDING_MONTHLY)}/month', 'save': ''},
        {'key': 'founding-annual', 'name': 'Founding 50 Annual', 'note': 'By selection',
         'monthly_eq': f'${FOUNDING_ANNUAL / 12:.2f}', 'billed': f'{money(FOUNDING_ANNUAL)}/year', 'save': ''},
        {'key': 'monthly', 'name': 'Monthly', 'note': '',
         'monthly_eq': money(MONTHLY), 'billed': f'{money(MONTHLY)}/month', 'save': ''},
        {'key': 'quarterly', 'name': 'Quarterly', 'note': '',
         'monthly_eq': money(quarterly_monthly), 'billed': f'{money(QUARTERLY)}/quarter',
         'save': f'Save {money(MONTHLY * 12 - QUARTERLY * 4)}/year'},
        {'key': 'annual', 'name': 'Annual', 'note': '',
         'monthly_eq': money(annual_monthly), 'billed': f'{money(ANNUAL)}/year',
         'save': f'Save {money(MONTHLY * 12 - ANNUAL)}/year'},
    ]
    return {
        'plans': plans,
        'founding_price': money(FOUNDING_MONTHLY),
        'founding_annual': money(FOUNDING_ANNUAL),
        'extra_user': f'{money(EXTRA_USER_MONTHLY)}/month',
        'extra_user_periods': (
            f'{money(EXTRA_USER_MONTHLY)}/month, {money(EXTRA_USER_MONTHLY * 3)}/quarter '
            f'or {money(EXTRA_USER_MONTHLY * 12)}/year'
        ),
        'owner_minutes': OWNER_MINUTES,
        'extra_user_minutes': EXTRA_USER_MINUTES,
        'minutes_examples': [
            {'users': n, 'minutes': OWNER_MINUTES + n * EXTRA_USER_MINUTES}
            for n in MINUTES_EXAMPLE_USERS
        ],
    }
