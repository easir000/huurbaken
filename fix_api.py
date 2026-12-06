api_code = """from flask import request, jsonify
from . import main_bp
from ...extensions import csrf, limiter
from ...services.validation import validate_lead_form
from ...services.lead_service import save_lead
import logging

logger = logging.getLogger(__name__)

@main_bp.route('/api/submit', methods=['POST'])
@csrf.exempt  # Exempt API from CSRF (we use honeypot + rate limit instead)
@limiter.limit("5 per minute")
def submit_lead():
    try:
        data = request.get_json(force=True, silent=True) or {}
    except Exception:
        data = {}

    # Honeypot: bots fill hidden 'website' field -> silently pretend success
    if data.get('website'):
        return jsonify({'success': True, 'reference': 'BOT-CAUGHT'}), 201

    errors = validate_lead_form(data)
    if errors:
        return jsonify({'success': False, 'errors': errors}), 422

    try:
        lead = save_lead(data, request.remote_addr, str(request.user_agent))
        return jsonify({'success': True, 'reference': lead.reference_id}), 201
    except Exception as e:
        logger.exception("Lead save failed")
        return jsonify({'success': False, 'error': 'Database error'}), 500
"""

with open('huurbaken/blueprints/main/api.py', 'w', encoding='utf-8') as f:
    f.write(api_code)

print("✅ API endpoint fixed! (CSRF exempted, JSON parsing hardened)")