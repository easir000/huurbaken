import os

INDEX_HTML = r'''{% extends "base.html" %}
{% block content %}
  <section class="bg-gradient-to-br from-primary to-secondary text-white py-20 px-4">
    <div class="max-w-4xl mx-auto text-center">
      <h2 class="text-4xl md:text-5xl font-bold mb-6">{{ t.hero.title }}</h2>
      <p class="text-xl md:text-2xl mb-8 text-blue-100">{{ t.hero.subtitle }}</p>
      <a href="#contact" class="inline-block bg-accent hover:bg-yellow-600 text-white font-bold py-3 px-8 rounded-lg transition">{{ t.hero.cta }}</a>
    </div>
  </section>

  <section class="py-16 bg-gray-50">
    <div class="max-w-6xl mx-auto px-4 text-center">
      <h3 class="text-3xl font-bold text-primary mb-12">{{ t.benefits.title }}</h3>
      <div class="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
        {% for b in t.benefits['items'] %}
        <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h4 class="font-semibold text-primary mb-1">{{ b.title }}</h4>
          <p class="text-sm text-gray-600">{{ b.description }}</p>
        </div>
        {% endfor %}
      </div>
    </div>
  </section>

  <section id="contact" class="py-20 bg-white">
    <div class="max-w-3xl mx-auto px-4">
      <div class="bg-gray-50 border border-gray-200 rounded-2xl shadow-xl p-8 md:p-12">
        <h2 class="text-3xl font-bold text-center text-primary mb-2">{{ t.form.title }}</h2>
        <p class="text-center text-gray-600 mb-8">{{ t.form.subtitle }}</p>

        <form id="lead-form" method="POST" action="/api/submit" class="space-y-5">
          <input type="text" name="website" class="hidden" tabindex="-1" autocomplete="off">
          <div class="grid md:grid-cols-2 gap-5">
            <div><label class="block text-sm font-medium mb-1">{{ t.form.name }} *</label>
              <input name="name" required class="w-full px-4 py-3 border rounded-lg"></div>
            <div><label class="block text-sm font-medium mb-1">{{ t.form.email }} *</label>
              <input name="email" type="email" required class="w-full px-4 py-3 border rounded-lg"></div>
            <div><label class="block text-sm font-medium mb-1">{{ t.form.phone }} *</label>
              <input name="phone" type="tel" required class="w-full px-4 py-3 border rounded-lg"></div>
            <div><label class="block text-sm font-medium mb-1">{{ t.form.propertyType }} *</label>
              <select name="propertyType" required class="w-full px-4 py-3 border rounded-lg bg-white">
                <option value="">{{ t.form.select }}</option>
                {% for type in t.form.types %}<option value="{{ type }}">{{ type }}</option>{% endfor %}
              </select></div>
          </div>
          <div><label class="block text-sm font-medium mb-1">{{ t.form.address }} *</label>
            <input name="address" required class="w-full px-4 py-3 border rounded-lg"></div>
          <div id="form-errors" class="text-red-600 text-sm hidden"></div>
          <button type="submit" class="w-full bg-accent hover:bg-yellow-600 text-white font-bold py-4 rounded-lg transition text-lg">
            {{ t.form.submit }}
          </button>
          <p class="text-xs text-center text-gray-500">{{ t.hero.no_obligation }}</p>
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

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(INDEX_HTML)

print("✅ index.html rewritten with POST method + inline JS")