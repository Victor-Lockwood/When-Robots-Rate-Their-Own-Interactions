import base64
from enum import Enum

import file_helpers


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

def transcribe_and_add_audio_to_chat(chat: list, audio_path, whisper_model, role="user"):
    message = file_helpers.transcribe_audio(audio_path, whisper_model)
    chat = add_to_chat(chat, message, role)

    return chat

def add_image_to_chat(chat: list, image_path, message_text, role="user"):
    with open(image_path, "rb") as image:
        encoded_image = base64.b64encode(image.read()).decode('utf-8')

    url = "data:image/jpeg;base64," + str(encoded_image)

    message = {
                "role": role,
                "content": [
                    {"type": "text", "text": message_text},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": url
                        }
                    }
                ]
            }

    chat.append(message)

    return chat

def send_chat(chat, client, gpt_model, add_response_to_chat=False):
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