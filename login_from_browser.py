from instagrapi import Client
import browser_cookie3

cl = Client()

# Load cookies from Chrome automatically
cookies = browser_cookie3.chrome(domain_name=".instagram.com")

cl.set_cookies(cookies)

# Verify login
cl.get_timeline_feed()

# Save session
cl.dump_settings("session.json")

print("Login successful. session.json saved.")
