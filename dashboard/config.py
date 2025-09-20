# Utility to load environment variables for API keys and config
import os
from dotenv import load_dotenv

load_dotenv()

TOMTOM_API_KEY = os.getenv("TOMTOM_API_KEY")

# Add more config variables as needed
