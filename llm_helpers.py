import base64
from enum import Enum
from anthropic import Anthropic

import file_helpers


class Roles(Enum):
    assistant = 1,
    user = 2,
    system = 3

class ClaudeHelper:
    def __init__(self, api_key, model):
        self.system_prompt = ""

        with open("systemprompt.txt") as f:
            self.system_prompt = f.read()

        self.client = Anthropic(
            api_key=api_key
        )

        self.chat = []
        self.model = model


    def add_to_chat(self, message_text, role="assistant"):

        message = {
            "role": role,
            "content": [
                {
                    "type": "text",
                    "text": message_text
                 }
            ]
        }

        self.chat.append(message)
        return self.chat


    def transcribe_and_add_audio_to_chat(self, audio_path, whisper_model, role="user"):
        message = file_helpers.transcribe_audio(audio_path, whisper_model)
        self.add_to_chat(message, role)

        return self.chat, message


    def add_image_to_chat(self, image_path, message_text, role="user"):
        with open(image_path, "rb") as image:
            encoded_image = base64.b64encode(image.read()).decode('utf-8')

        message = {
            "role": role,
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": encoded_image
                    }
                },
                {
                    "type": "text",
                    "text": message_text
                }
            ]
        }

        self.chat.append(message)
        return self.chat



    def send_chat(self, add_response_to_chat=False, cust_system_prompt = None):

        sys_prompt_to_use = self.system_prompt
        if cust_system_prompt is not None:
            sys_prompt_to_use = cust_system_prompt

        response = self.client.messages.create(
            system=sys_prompt_to_use,
            max_tokens=1024,
            messages=self.chat,
            model=self.model
        )

        response_text = response.content[0].text

        if add_response_to_chat:
            self.add_to_chat(response_text, Roles.assistant.name)

        return self.chat, response_text


    def send_text(self, text, role, add_response_to_chat=False):
        self.add_to_chat(text, role)
        chat, response = self.send_chat(add_response_to_chat)

        if add_response_to_chat:
            self.add_to_chat(response, Roles.assistant.name)

        return chat, response