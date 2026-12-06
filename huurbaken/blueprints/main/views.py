from flask import render_template, request
from . import main_bp
from ...services.i18n import get_current_lang, load_translations

@main_bp.route('/')
def index():
    lang = get_current_lang()
    t = load_translations(lang)
    return render_template('index.html', t=t, lang=lang)
