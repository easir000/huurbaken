import logging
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
