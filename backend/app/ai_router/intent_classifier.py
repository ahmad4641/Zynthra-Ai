import re
from enum import Enum

class Intent(str, Enum):
    CODE = "code"
    FILE = "file"
    MEMORY = "memory"
    RESEARCH = "research"
    VISION = "vision"
    VOICE = "voice"
    CHAT = "chat"

CODE_PATTERN = re.compile(r"(def |function |class |import |```|<html|SELECT |npm |pip |flutter|react|vue)", re.IGNORECASE)
MEMORY_PATTERN = re.compile(r"(my name is|remember|my company|i am|we use|our project)", re.IGNORECASE)
FILE_PATTERN = re.compile(r"(analyze this|this pdf|this document|summarize file)", re.IGNORECASE)
RESEARCH_PATTERN = re.compile(r"(search the web|research|find the latest|who is)", re.IGNORECASE)
VISION_PATTERN = re.compile(r"(describe this image|look at this picture|analyze photo|what is in this image)", re.IGNORECASE)
VOICE_PATTERN = re.compile(r"(transcribe|voice note|convert audio|speak this)", re.IGNORECASE)

def classify_intent(prompt: str) -> Intent:
    """Classifies user prompt into an Intent using regex for MVP."""
    if VISION_PATTERN.search(prompt):
        return Intent.VISION
        
    if VOICE_PATTERN.search(prompt):
        return Intent.VOICE
        
    if MEMORY_PATTERN.search(prompt):
        return Intent.MEMORY
    
    if FILE_PATTERN.search(prompt):
        return Intent.FILE

    if CODE_PATTERN.search(prompt):
        return Intent.CODE
        
    if RESEARCH_PATTERN.search(prompt):
        return Intent.RESEARCH
        
    return Intent.CHAT
