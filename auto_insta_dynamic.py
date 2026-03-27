import os
import time
import base64
from openai import OpenAI
from instagrapi import Client
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("")
IG_USERNAME = os.getenv("name")
IG_PASSWORD = os.getenv("password")

POST_INTERVAL = 3600  # 1 hour recommended

openai_client = OpenAI(api_key=OPENAI_API_KEY)
ig_client = Client()


# LOGIN
def login_instagram():

    SESSION_ID = ""

    ig_client.login_by_sessionid(SESSION_ID)

    print("Instagram login successful via sessionid")



# GENERATE NEW UNIQUE PROMPT EVERY TIME
def generate_prompt():

    response = openai_client.responses.create(
        model="gpt-4.1-mini",
        input="""
        Generate ONE unique cinematic motivational image prompt.
        Make it creative, emotional, and symbolic.
        Only return the prompt text.
        """
    )

    prompt = response.output_text.strip()

    print("New prompt:", prompt)
    return prompt


# GENERATE IMAGE
def generate_image(prompt):

    result = openai_client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    image_base64 = result.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)

    filename = f"post_{int(time.time())}.png"

    with open(filename, "wb") as f:
        f.write(image_bytes)

    return filename


# GENERATE CAPTION + RELEVANT HASHTAGS
def generate_caption(prompt):

    response = openai_client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
        Write Instagram caption based on this prompt:

        {prompt}

        Include:
        - Motivational caption
        - 15 highly relevant hashtags
        - Make hashtags specific and trending

        Format:
        Caption text

        #hashtag1 #hashtag2 #hashtag3
        """
    )

    caption = response.output_text.strip()

    print("Caption generated")
    return caption


# POST
def post_to_instagram(image, caption):

    ig_client.photo_upload(image, caption)

    print("Posted successfully")


# MAIN LOOP
def main():

    login_instagram()

    while True:

        try:

            prompt = generate_prompt()

            image = generate_image(prompt)

            caption = generate_caption(prompt)

            post_to_instagram(image, caption)

            print(f"Waiting {POST_INTERVAL} seconds...\n")

            time.sleep(POST_INTERVAL)

        except Exception as e:

            print("Error:", e)

            time.sleep(60)


if __name__ == "__main__":
    main()
