import base64
from enum import Enum


class Roles(Enum):
    assistant = 1,
    user = 2,
    system = 3

def add_to_chat(chat: list, message_text, role="assistant"):

    message = {
        "role": role,
        "content": [
            {
                "type": "text",
                "text": message_text
             }
        ]
    }

    chat.append(message)
    return chat

def add_audio_to_chat(chat: list, audio_encoding, message_text, role="user", audio_format="mp3"):
    message = {
                "role": role,
                "content": [
                    {"type": "text", "text": message_text},
                    {
                        "type": "input_audio",
                        "input_audio": {
                            "data": audio_encoding,
                            "format": audio_format  # <--- Now set to 'mp3'
                        }
                    }
                ]
            }

    chat.append(message)

    return chat

def send_audio(chat, audio_path, text, client, gpt_model, add_response_to_chat=False):
    # Open the audio file and convert to base64
    with open(audio_path, "rb") as f:
        audio_data = f.read()
        audio_b64 = base64.b64encode(audio_data).decode()

    chat = add_audio_to_chat(chat, audio_b64, text, audio_format="wav")
    response = client.chat.completions.create(model=gpt_model, messages=chat)
    message = response.choices[0].message.content

    if add_response_to_chat:
        chat = add_to_chat(chat, message, role=Roles.assistant.name)

    return chat, message

def send_text(chat, text, client, gpt_model, role, add_response_to_chat=False):
    chat = add_to_chat(chat, text, role)
    response = client.chat.completions.create(model=gpt_model, messages=chat)
    message = response.choices[0].message.content

    if add_response_to_chat:
        chat = add_to_chat(chat, message, role=Roles.assistant.name)

    return chat, message