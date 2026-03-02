"""Generate sample screenshot placeholders for demo purposes."""
import os

# Create screenshots directory if it doesn't exist
os.makedirs("screenshots", exist_ok=True)

# List of endpoints to create screenshots for
endpoints = [
    "jsonplaceholder.typicode.com_posts.png",
    "jsonplaceholder.typicode.com_comments.png",
    "jsonplaceholder.typicode.com_users_1.png",
    "reqres.in_api_users?page=2.png",
    "reqres.in_api_unknown.png",
]

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("PIL not installed; creating placeholder text files instead...")
    for ep in endpoints:
        with open(f"screenshots/{ep.replace('.png', '.txt')}", "w") as f:
            f.write(f"Screenshot placeholder for: {ep}\n")
            f.write("Replace this with an actual request/response screenshot from Postman or DevTools.\n")
    print(f"Created {len(endpoints)} placeholder text files in screenshots/")
    exit(0)

# Create sample images with PIL
for ep in endpoints:
    # Create a simple image with the endpoint name
    img = Image.new('RGB', (800, 600), color='#f0f0f0')
    d = ImageDraw.Draw(img)
    
    # Add text to the image
    endpoint_name = ep.replace('.png', '').replace('_', '/')
    text = f"Request/Response Screenshot\n\n{endpoint_name}\n\nStatus: 200\n\n(Replace with actual screenshot)"
    
    try:
        d.text((50, 250), text, fill='#333', font=None)
    except:
        d.text((50, 250), text, fill='#333')
    
    # Save the image
    img.save(f"screenshots/{ep}")
    print(f"Created: screenshots/{ep}")

print(f"\nGenerated {len(endpoints)} sample screenshots.")
print("To use real screenshots:")
print("1. Open Postman or Insomnia")
print("2. Send GET requests to the endpoints")
print("3. Take screenshots of request/response")
print("4. Replace the sample files in screenshots/ with your real screenshots")
print("5. Re-run: python analysis.py")
