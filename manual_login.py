from instagrapi import Client

cl = Client()

# This opens verification flow properly
cl.login("name", "password", verification_code="")

# Save session
cl.dump_settings("session.json")

print("Session saved successfully!")
