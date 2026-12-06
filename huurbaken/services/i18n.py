import json
import os
from functools import lru_cache
from flask import request, session

SUPPORTED_LANGS = {'nl', 'en'}
DEFAULT_LANG = 'nl'

@lru_cache(maxsize=2)
def load_translations(lang: str) -> dict:
    """Cached translation loader — reads file once per language."""
    # Resolve path relative to this file: go up to project root, then into translations/
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    path = os.path.join(base_dir, 'translations', f'{lang}.json')
    
    if not os.path.exists(path):
        # Fallback to default language
        path = os.path.join(base_dir, 'translations', f'{DEFAULT_LANG}.json')
    
    # FIX: Use 'utf-8-sig' to safely ignore Windows BOM characters
    with open(path, 'r', encoding='utf-8-sig') as f:
        return json.load(f)


def get_current_lang() -> str:
    """
    Language resolution priority:
    1. URL query param (?lang=en)
    2. Session
    3. Accept-Language header
    4. Default (nl)
    """
    # 1. Explicit query param
    lang = request.args.get('lang')
    if lang in SUPPORTED_LANGS:
        session['lang'] = lang
        return lang
    
    # 2. Session
    if 'lang' in session and session['lang'] in SUPPORTED_LANGS:
        return session['lang']
    
    # 3. Browser preference
    try:
        accept = request.accept_languages.best_match(SUPPORTED_LANGS)
        if accept:
            session['lang'] = accept
            return accept
    except Exception:
        pass
    
    # 4. Default
    return DEFAULT_LANG


def t(key: str, lang: str = None) -> str:
    """
    Get translation by dot-notation key.
    Example: t('hero.title') -> "We buy your rented property..."
    """
    lang = lang or get_current_lang()
    translations = load_translations(lang)
    
    keys = key.split('.')
    value = translations
    for k in keys:
        if isinstance(value, dict) and k in value:
            value = value[k]
        else:
            return key  # Return the key itself as fallback
    return value
