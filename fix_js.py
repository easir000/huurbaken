js_code = r"""
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('lead-form');
    if (!form) return;

    form.addEventListener('submit', async function(e) {
        e.preventDefault(); // STOP the default GET request!
        
        const btn = form.querySelector('button[type=submit]');
        const errBox = document.getElementById('form-errors');
        const originalText = btn.textContent;
        
        btn.disabled = true;
        btn.textContent = 'Processing...';
        if(errBox) errBox.classList.add('hidden');

        const formData = new FormData(form);
        formData.delete('website'); // Remove honeypot field
        
        const data = Object.fromEntries(formData.entries());

        try {
            const token = document.querySelector('meta[name="csrf-token"]')?.content;
            const response = await fetch('/api/submit', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': token
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                form.innerHTML = `
                    <div class="text-center py-8">
                        <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-green-100 flex items-center justify-center">
                            <svg class="w-9 h-9 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        </div>
                        <h3 class="text-xl font-bold text-green-800 mb-1">Thank you! We received your request.</h3>
                        <p class="text-gray-600">Reference: <strong>${result.reference}</strong></p>
                    </div>
                `;
            } else {
                if (errBox && result.errors) {
                    errBox.textContent = Object.values(result.errors).join(' | ');
                    errBox.classList.remove('hidden');
                }
                btn.disabled = false;
                btn.textContent = originalText;
            }
        } catch (error) {
            console.error('Submission error:', error);
            if (errBox) {
                errBox.textContent = 'Network error. Please try again.';
                errBox.classList.remove('hidden');
            }
            btn.disabled = false;
            btn.textContent = originalText;
        }
    });
});
"""

with open('static/js/form.js', 'w', encoding='utf-8') as f:
    f.write(js_code)
    
print("✅ form.js successfully rewritten!")