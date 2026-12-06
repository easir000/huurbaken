import json

en_data = {
  "nav": {"home": "Home", "howItWorks": "How it works", "about": "About us", "contact": "Contact"},
  "hero": {"title": "We buy your rented property directly from you", "subtitle": "Fast, fair, and hassle-free. Receive a fair price for your rental property.", "cta": "Sell your property", "postal_placeholder": "Enter your postal code", "get_valuation": "Get my free valuation", "no_obligation": "Free & non-binding • Response within 24h"},
  "trust": {"rating": "4.8/5 on Trustpilot", "properties": "350+ properties bought", "years": "12 years of experience"},
  "benefits": {"title": "Why owners choose Huurbaken", "items": [
    {"title": "Direct sale", "description": "No agents, no commissions. We buy straight from you."},
    {"title": "Cash in 2 weeks", "description": "A fast, guaranteed process. No waiting for buyers."},
    {"title": "Fair market price", "description": "Transparent valuation based on real market data."},
    {"title": "Zero hassle", "description": "We handle all paperwork, notary and transfer costs."}
  ]},
  "process": {"title": "How it works", "steps": [
    {"number": "1", "title": "Tell us about your property", "description": "Share a few details. Takes 2 minutes."},
    {"number": "2", "title": "Free valuation", "description": "Our experts assess it and make a fair offer."},
    {"number": "3", "title": "Accept the offer", "description": "Happy? We arrange everything for you."},
    {"number": "4", "title": "Receive your money", "description": "Payment within 2 weeks. Simple."}
  ]},
  "form": {"title": "Sell your property to Huurbaken", "subtitle": "Fill in the form and we'll contact you within 24 hours.", "name": "Full name", "email": "Email", "phone": "Phone", "address": "Property address", "propertyType": "Property type", "message": "Extra info (optional)", "types": ["Apartment", "Single-family home", "Semi-detached", "Terraced house", "Detached house", "Other"], "select": "Select a type...", "submit": "Request my free valuation", "success": "Thank you! We received your request and will contact you within 24 hours.", "ref": "Your reference"},
  "footer": {"rights": "All rights reserved", "privacy": "Privacy Policy", "terms": "Terms & Conditions"},
  "cookie": {"text": "We use cookies to improve your experience and for analytics.", "accept": "Accept all", "reject": "Reject", "learn": "Privacy Policy"}
}

nl_data = {
  "nav": {"home": "Home", "howItWorks": "Hoe het werkt", "about": "Over ons", "contact": "Contact"},
  "hero": {"title": "Wij kopen uw verhuurde woning direct van u", "subtitle": "Snel, eerlijk en zonder gedoe. Ontvang een eerlijke prijs voor uw huurwoning.", "cta": "Verkoop uw woning", "postal_placeholder": "Voer uw postcode in", "get_valuation": "Gratis waardebepaling", "no_obligation": "Gratis & vrijblijvend • Antwoord binnen 24u"},
  "trust": {"rating": "4,8/5 op Trustpilot", "properties": "350+ woningen aangekocht", "years": "12 jaar ervaring"},
  "benefits": {"title": "Waarom eigenaren voor Huurbaken kiezen", "items": [
    {"title": "Directe verkoop", "description": "Geen makelaars, geen provisies. Wij kopen rechtstreeks van u."},
    {"title": "Geld binnen 2 weken", "description": "Een snel en gegarandeerd proces. Geen wachten op kopers."},
    {"title": "Eerlijke marktprijs", "description": "Transparante waardering op basis van echte marktinformatie."},
    {"title": "Zonder gedoe", "description": "Wij regelen alle paperwork, notaris en overdrachtskosten."}
  ]},
  "process": {"title": "Hoe werkt het?", "steps": [
    {"number": "1", "title": "Vertel over uw woning", "description": "Deel een paar gegevens. Duurt 2 minuten."},
    {"number": "2", "title": "Gratis waardebepaling", "description": "Onze experts beoordelen en doen een eerlijk aanbod."},
    {"number": "3", "title": "Accepteer het aanbod", "description": "Akkoord? Wij regelen alles voor u."},
    {"number": "4", "title": "Ontvang uw geld", "description": "Betaling binnen 2 weken. Eenvoudig."}
  ]},
  "form": {"title": "Verkoop uw woning aan Huurbaken", "subtitle": "Vul het formulier in en wij nemen binnen 24 uur contact met u op.", "name": "Volledige naam", "email": "E-mail", "phone": "Telefoon", "address": "Adres van de woning", "propertyType": "Type woning", "message": "Extra info (optioneel)", "types": ["Appartement", "Eengezinswoning", "Twee-onder-een-kap", "Rijtjeshuis", "Vrijstaande woning", "Anders"], "select": "Kies een type...", "submit": "Vraag gratis waardebepaling aan", "success": "Bedankt! Wij hebben uw aanvraag ontvangen en nemen binnen 24 uur contact met u op.", "ref": "Uw referentie"},
  "footer": {"rights": "Alle rechten voorbehouden", "privacy": "Privacybeleid", "terms": "Algemene voorwaarden"},
  "cookie": {"text": "Wij gebruiken cookies om uw ervaring te verbeteren en voor analyse.", "accept": "Accepteer alles", "reject": "Weigeren", "learn": "Privacybeleid"}
}

with open('translations/en.json', 'w', encoding='utf-8') as f:
    json.dump(en_data, f, indent=2, ensure_ascii=False)
print("✅ en.json updated successfully!")

with open('translations/nl.json', 'w', encoding='utf-8') as f:
    json.dump(nl_data, f, indent=2, ensure_ascii=False)
print("✅ nl.json updated successfully!")