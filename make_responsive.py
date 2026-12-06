import os

# 1. Responsive Base Template (Mobile-first header)
base_html = r'''<!DOCTYPE html>
<html lang="{{ lang }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="csrf-token" content="{{ csrf_token() }}">
    <title>Huurbaken — {{ t.hero.title }}</title>
    <link rel="icon" type="image/svg+xml" href="{{ url_for('static', filename='icons/favicon.svg') }}">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>tailwind.config={theme:{extend:{colors:{primary:'#1E3A5F',secondary:'#2C5F8D',accent:'#E8A838'}}}};</script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>body{font-family:'Inter',system-ui,sans-serif}</style>
</head>
<body class="bg-gray-50 text-gray-800">
    <!-- Responsive Header -->
    <header class="bg-primary text-white p-4 shadow-md sticky top-0 z-50">
        <div class="max-w-6xl mx-auto flex flex-col sm:flex-row justify-between items-center gap-4">
            <a href="/" class="flex items-center gap-2">
                <img src="{{ url_for('static', filename='icons/logo.svg') }}" alt="Huurbaken" class="h-8 sm:h-9">
            </a>
            <nav class="flex gap-4 items-center text-sm sm:text-base">
                <a href="/?lang=nl" class="hover:text-accent {{ 'font-bold text-accent' if lang == 'nl' else '' }}">NL</a>
                <span class="text-gray-400">|</span>
                <a href="/?lang=en" class="hover:text-accent {{ 'font-bold text-accent' if lang == 'en' else '' }}">EN</a>
            </nav>
        </div>
    </header>
    
    <main>{% block content %}{% endblock %}</main>
    
    <footer class="bg-gray-800 text-gray-400 text-center p-6 mt-12">
        <p class="text-sm">&copy; 2026 Huurbaken. {{ t.footer.rights }}.</p>
    </footer>

    {% include "partials/_cookie_consent.html" %}
</body>
</html>'''

# 2. Responsive Index Template (Scaled typography, touch-friendly form)
index_html = r'''{% extends "base.html" %}
{% block content %}
  <!-- Hero Section -->
  <section class="bg-gradient-to-br from-primary to-secondary text-white py-12 sm:py-20 px-4">
    <div class="max-w-4xl mx-auto text-center">
      <h2 class="text-3xl sm:text-4xl md:text-5xl font-bold mb-4 sm:mb-6 leading-tight">{{ t.hero.title }}</h2>
      <p class="text-lg sm:text-xl md:text-2xl mb-8 text-blue-100 px-2">{{ t.hero.subtitle }}</p>
      <a href="#contact" class="inline-block bg-accent hover:bg-yellow-600 text-white font-bold py-3 px-8 rounded-lg transition text-base sm:text-lg min-h-[48px] flex items-center justify-center">{{ t.hero.cta }}</a>
    </div>
  </section>

  <!-- Benefits Section -->
  <section class="py-12 sm:py-16 bg-gray-50">
    <div class="max-w-6xl mx-auto px-4">
      <h3 class="text-2xl sm:text-3xl font-bold text-center text-primary mb-8 sm:mb-12">{{ t.benefits.title }}</h3>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6">
        {% for b in t.benefits['items'] %}
        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h4 class="font-semibold text-primary mb-2 text-lg">{{ b.title }}</h4>
          <p class="text-sm text-gray-600">{{ b.description }}</p>
        </div>
        {% endfor %}
      </div>
    </div>
  </section>

  <!-- Testimonials Section -->
  {% include "partials/_testimonials.html" %}

  <!-- Contact Form Section -->
  <section id="contact" class="py-12 sm:py-20 bg-white px-4">
    <div class="max-w-3xl mx-auto">
      <div class="bg-gray-50 border border-gray-200 rounded-2xl shadow-xl p-6 sm:p-8 md:p-12">
        <h2 class="text-2xl sm:text-3xl font-bold text-center text-primary mb-2">{{ t.form.title }}</h2>
        <p class="text-center text-gray-600 mb-8 text-sm sm:text-base">{{ t.form.subtitle }}</p>

        <form id="lead-form" method="POST" action="/api/submit" class="space-y-4 sm:space-y-5">
          <input type="text" name="website" class="hidden" tabindex="-1" autocomplete="off">
          
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-5">
            <div>
              <label class="block text-sm font-medium mb-1">{{ t.form.name }} *</label>
              <input name="name" required class="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-accent focus:border-transparent min-h-[44px]">
            </div>
            <div>
              <label class="block text-sm font-medium mb-1">{{ t.form.email }} *</label>
              <input name="email" type="email" required class="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-accent focus:border-transparent min-h-[44px]">
            </div>
            <div>
              <label class="block text-sm font-medium mb-1">{{ t.form.phone }} *</label>
              <input name="phone" type="tel" required class="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-accent focus:border-transparent min-h-[44px]">
            </div>
            <div>
              <label class="block text-sm font-medium mb-1">{{ t.form.propertyType }} *</label>
              <select name="propertyType" required class="w-full px-4 py-3 border rounded-lg bg-white focus:ring-2 focus:ring-accent min-h-[44px]">
                <option value="">{{ t.form.select }}</option>
                {% for type in t.form.types %}<option value="{{ type }}">{{ type }}</option>{% endfor %}
              </select>
            </div>
          </div>
          
          <div>
            <label class="block text-sm font-medium mb-1">{{ t.form.address }} *</label>
            <input name="address" required class="w-full px-4 py-3 border rounded-lg focus:ring-2 focus:ring-accent focus:border-transparent min-h-[44px]">
          </div>
          
          <div id="form-errors" class="text-red-600 text-sm hidden"></div>
          
          <button type="submit" class="w-full bg-accent hover:bg-yellow-600 text-white font-bold py-4 rounded-lg transition text-base sm:text-lg min-h-[52px]">
            {{ t.form.submit }}
          </button>
          <p class="text-xs text-center text-gray-500 mt-2">{{ t.hero.no_obligation }}</p>
        </form>
      </div>
    </div>
  </section>

  <script>
  document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('lead-form');
    if (!form) return;
    form.addEventListener('submit', function(e) {
      e.preventDefault();
      var btn = form.querySelector('button[type=submit]');
      var errBox = document.getElementById('form-errors');
      var orig = btn.textContent;
      btn.disabled = true;
      btn.textContent = 'Processing...';
      if (errBox) errBox.classList.add('hidden');

      var fd = new FormData(form);
      fd.delete('website');
      var data = {};
      fd.forEach(function(v, k) { data[k] = v; });

      var token = '';
      var m = document.querySelector('meta[name="csrf-token"]');
      if (m) token = m.getAttribute('content');

      fetch('/api/submit', {
        method: 'POST',
        headers: {'Content-Type': 'application/json', 'X-CSRFToken': token},
        body: JSON.stringify(data)
      })
      .then(function(r) { return r.json(); })
      .then(function(res) {
        if (res.success) {
          form.innerHTML = '<div class="text-center py-8">' +
            '<div class="w-16 h-16 mx-auto mb-4 rounded-full bg-green-100 flex items-center justify-center">' +
            '<svg class="w-9 h-9 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">' +
            '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg></div>' +
            '<h3 class="text-xl font-bold text-green-800 mb-1">Thank you! We received your request.</h3>' +
            '<p class="text-gray-600">Reference: <strong>' + res.reference + '</strong></p></div>';
        } else {
          if (errBox && res.errors) {
            var msgs = [];
            for (var k in res.errors) msgs.push(res.errors[k]);
            errBox.textContent = msgs.join(' | ');
            errBox.classList.remove('hidden');
          }
          btn.disabled = false;
          btn.textContent = orig;
        }
      })
      .catch(function() {
        if (errBox) { errBox.textContent = 'Network error. Try again.'; errBox.classList.remove('hidden'); }
        btn.disabled = false;
        btn.textContent = orig;
      });
    });
  });
  </script>
{% endblock %}'''

# Write files
with open('templates/base.html', 'w', encoding='utf-8') as f: f.write(base_html)
with open('templates/index.html', 'w', encoding='utf-8') as f: f.write(index_html)

print("✅ Templates updated with bulletproof responsive design!")