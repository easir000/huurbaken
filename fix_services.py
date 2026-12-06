validation_code = """import re

EMAIL_RE = re.compile(r'^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$')
ALLOWED_TYPES = {
    "Apartment", "Single-family home", "Semi-detached", "Terraced house",
    "Detached house", "Other",
    "Appartement", "Eengezinswoning", "Twee-onder-een-kap",
    "Rijtjeshuis", "Vrijstaande woning", "Anders",
}

def validate_lead_form(data: dict) -> dict:
    errors = {}
    if not data.get('name') or len(data['name'].strip()) < 2:
        errors['name'] = 'Please enter your full name.'
    if not data.get('email') or not EMAIL_RE.match(data['email'].strip()):
        errors['email'] = 'Please enter a valid email.'
    phone = (data.get('phone') or '').strip()
    if not re.sub(r'\\D', '', phone) or len(re.sub(r'\\D', '', phone)) < 7:
        errors['phone'] = 'Please enter a valid phone number.'
    if not data.get('address') or len(data['address'].strip()) < 5:
        errors['address'] = 'Please enter the property address.'
    if data.get('propertyType') not in ALLOWED_TYPES:
        errors['propertyType'] = 'Please select a valid property type.'
    return errors
"""

lead_service_code = """import logging
from ..extensions import db
from ..models.lead import Lead

logger = logging.getLogger(__name__)

def save_lead(data: dict, ip: str, user_agent: str) -> Lead:
    lead = Lead(
        name=data['name'].strip(),
        email=data['email'].strip(),
        phone=data['phone'].strip(),
        address=data['address'].strip(),
        property_type=data['propertyType'],
        message=(data.get('message') or '').strip(),
    )
    db.session.add(lead)
    db.session.commit()
    logger.info("Saved lead %s from %s", lead.reference_id, ip)
    return lead
"""

with open('huurbaken/services/validation.py', 'w', encoding='utf-8') as f:
    f.write(validation_code)
print("✅ validation.py fixed!")

with open('huurbaken/services/lead_service.py', 'w', encoding='utf-8') as f:
    f.write(lead_service_code)
print("✅ lead_service.py fixed!")