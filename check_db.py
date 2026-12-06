from huurbaken import create_app
from huurbaken.models.lead import Lead

app = create_app()
with app.app_context():
    leads = Lead.query.all()
    print(f"📊 Total leads in database: {len(leads)}")
    for l in leads:
        print(f"   - {l.reference_id} | {l.name} | {l.email}")