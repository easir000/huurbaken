with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the Jinja2 conflict: change .items to ['items']
content = content.replace("t.benefits.items", "t.benefits['items']")

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)
    
print("✅ Fixed Jinja2 'items' conflict!")