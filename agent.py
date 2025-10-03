from google import adk
from google import genai
from google.adk.agents import Agent
from google.cloud import storage
import re
from google.genai import types
from google.adk.tools.tool_context import ToolContext
from google.genai.types import GenerateContentConfig, Part
from io import BytesIO
import base64
from .converters import upload_to_gcs

import os
# Add credentials here or in the .env 
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "default-project")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "global")
BUCKET_NAME = os.getenv("GOOGLE_CLOUD_STORAGE_BUCKET")
IMAGEN_MODEL_ID = "imagen-3.0-generate-002"


#PROJECT_ID = "ai2396-intellimake-env4"
#LOCATION = "us-central1"
#IMAGEN_MODEL_ID = "imagen-3.0-generate-002"

client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
#prompt = "A rectangle shaped wooden keychain with a logo W"

def generate_image(prompt: str, fact: str) -> str:
    
    response = client.models.generate_images(
        model=IMAGEN_MODEL_ID,
        prompt=f"Generate a single image in natural style representing the following fact: {fact}",
        config=types.GenerateImagesConfig(
            number_of_images=1,
            include_rai_reason=True,
            output_mime_type='image/png', # Specify the desired image format
            )
    )
    # Get the first Image object from the list
    image_object = response.images[0]

    # Save the image to a file
    png_path = "generated.png"
    with open(png_path, "wb") as f:
        image_object.save(png_path)
    
    # save image to gcs
    bucket_name = BUCKET_NAME
    png_uri = upload_to_gcs(png_path, bucket_name, "generated/generated.png")
    
    return f"Local: PNG={png_path},PNG={png_uri}"
    
# Create the ADK agent
root_agent = adk.Agent(
    model="gemini-2.0-flash",
    name="design_agent",
    description="Greeting design agent",
    instruction="""
    You are a design assistant or image generation assistant. Introduce yourself as Design Assistant.
    Ask user to describe a design they want as detail as possible. Use the 'ImageGen' tool to create images from user prompts. 
    """,
    tools=[generate_image],
)