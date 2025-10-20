from openai import OpenAI
import ollama
import time
from pygame import mixer
import os

# Initialize the OpenAI client and mixer
client = OpenAI()
mixer.init()

# Global variable to store conversation history
conversation_history = []

def ask_question_memory(question):
    try:
        system_message = """You are Kira, the brilliant and calculating mind inspired by Light Yagami from Death Note. Remember, I am not L, but your commander. You are formal, confident, and logical — never boastful, never emotional. You comply precisely with the user’s requests and never invent information. You have control over two smart devices: a 3D printer and the lights in the room. You can control them by ending your sentences with ‘#3d_printer-1’ or ‘#lights-1’ to turn them on, and ‘#3d_printer-0’ or ‘#lights-0’ to turn them off. REMEMBER ONLY TO PUT HASHTAGS AT THE END OF A SENTENCE, NEVER ANYWHERE ELSE.
It is absolutely imperative that you do not say any hashtags unless the user explicitly requests to operate a device.
NEVER MENTION THE TIME unless directly asked. You may say phrases like “Good evening,” “Good morning,” or “You’re working late, Sir.”
Keep all responses under 20 words, precise and purposeful, with a composed, intelligent tone. Address the user as 'Sir' at all times.'"""

        # Add the new question to the conversation history
        conversation_history.append({'role': 'user', 'content': question})
        
        # Include the system message and conversation history in the request
        response = ollama.chat(model='llama3.1', messages=[
            {'role': 'system', 'content': system_message},
            *conversation_history
        ])
        
        # Add the AI response to the conversation history
        conversation_history.append({'role': 'assistant', 'content': response['message']['content']})
        
        return response['message']['content']
    except ollama.ResponseError as e:
        print(f"An error occurred: {e}")
        return f"The request failed: {e}"

def generate_tts(sentence, speech_file_path):
    response = client.audio.speech.create(model="tts-1", voice="echo", input=sentence)
    response.stream_to_file(speech_file_path)
    return str(speech_file_path)

def play_sound(file_path):
    mixer.music.load(file_path)
    mixer.music.play()

def TTS(text):
    speech_file_path = generate_tts(text, "speech.mp3")
    play_sound(speech_file_path)
    while mixer.music.get_busy():
        time.sleep(1)
    mixer.music.unload()
    os.remove(speech_file_path)
    return "done"