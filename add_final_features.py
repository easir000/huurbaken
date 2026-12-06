import os

# 1. GDPR Cookie Banner Partial
cookie_html = """<div id="cookie-banner" class="fixed bottom-0 left-0 right-0 bg-white shadow-2xl border-t border-gray-200 p-4 z-50 hidden">
  <div class="max-w-6xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
    <p class="text-sm text-gray-700">
      {{ t.cookie.text }} <a href="#" class="text-primary underline font-medium">{{ t.cookie.learn }}</a>
    </p>
    <div class="flex gap-3">
      <button id="cookie-reject" class="px-4 py-2 text-sm text-gray-600 hover:text-gray-900 font-medium">{{ t.cookie.reject }}</button>
      <button id="cookie-accept" class="px-6 py-2 text-sm bg-primary text-white rounded hover:bg-blue-900 font-medium">{{ t.cookie.accept }}</button>
    </div>
  </div>
</div>
<script>
  (function() {
    if (!localStorage.getItem('cookie_consent')) {
      document.getElementById('cookie-banner').classList.remove('hidden');
    }
    document.getElementById('cookie-accept').onclick = function() {
      localStorage.setItem('cookie_consent', 'accepted');
      document.getElementById('cookie-banner').classList.add('hidden');
    };
    document.getElementById('cookie-reject').onclick = function() {
      localStorage.setItem('cookie_consent', 'rejected');
      document.getElementById('cookie-banner').classList.add('hidden');
    };
  })();
</script>"""

# 2. Testimonials Partial (Trust Signals)
testimonials_html = """<section class="py-16 bg-gray-50 border-t border-gray-200">
  <div class="max-w-6xl mx-auto px-4">
    <h3 class="text-3xl font-bold text-center text-primary mb-12">What property owners say</h3>
    <div class="grid md:grid-cols-3 gap-8">
      <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div class="flex text-accent mb-2">★★★★★</div>
        <p class="text-gray-600 mb-4">"The process was incredibly fast. I had my money in 10 days, and they handled all the notary paperwork."</p>
        <p class="font-semibold text-primary">— Jan V., Amsterdam</p>
      </div>
      <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div class="flex text-accent mb-2">★★★★★</div>
        <p class="text-gray-600 mb-4">"No hidden fees, no agents. Just a fair offer and a smooth transaction. Highly recommended."</p>
        <p class="font-semibold text-primary">— Sophie M., Rotterdam</p>
      </div>
      <div class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div class="flex text-accent mb-2">★★★★★</div>
        <p class="text-gray-600 mb-4">"I was skeptical at first, but the valuation was completely transparent. Great team."</p>
        <p class="font-semibold text-primary">— Thomas B., Utrecht</p>
      </div>
    </div>
  </div>
</section>"""

# Write files
os.makedirs('templates/partials', exist_ok=True)
with open('templates/partials/_cookie_consent.html', 'w', encoding='utf-8') as f: f.write(cookie_html)
with open('templates/partials/_testimonials.html', 'w', encoding='utf-8') as f: f.write(testimonials_html)

# Update base.html to include cookie banner before </body>
with open('templates/base.html', 'r', encoding='utf-8') as f: base = f.read()
if '{% include "partials/_cookie_consent.html" %}' not in base:
    base = base.replace('</body>', '    {% include "partials/_cookie_consent.html" %}\n</body>')
    with open('templates/base.html', 'w', encoding='utf-8') as f: f.write(base)

# Update index.html to include testimonials before the contact form
with open('templates/index.html', 'r', encoding='utf-8') as f: index = f.read()
if '{% include "partials/_testimonials.html" %}' not in index:
    index = index.replace('<section id="contact"', '{% include "partials/_testimonials.html" %}\n\n  <section id="contact"')
    with open('templates/index.html', 'w', encoding='utf-8') as f: f.write(index)

print("✅ Final features added: GDPR Cookie Banner + Testimonials!")