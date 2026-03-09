import time

import qi
import sys
import os

import openai_helpers
import robot
import file_helpers
import tests
import whisper

from openai import OpenAI
from dotenv import load_dotenv


if __name__ == '__main__':
    load_dotenv()

    # GPT Globals
    GPT_TOKEN = os.getenv("OPENAI_API_KEY")
    GPT_MODEL = "gpt-5-2025-08-07"

    # Robot Globals
    ROBOT_IP = "192.168.1.125"
    ROBOT_PORT = 9559
    ROBOT_PASS = os.getenv("ROBOT_PASS")

    # Get Whisper ready
    whisper_model = whisper.load_model("base")

    try:
        url = "tcp://" + ROBOT_IP + ":" + str(ROBOT_PORT)
        app = qi.Application(["SpeechrecTest", "--qi-url=" + url])
        app.start()
    except RuntimeError:
        print ("Can't connect to Naoqi at ip \"" + ROBOT_IP + "\" on port " + str(ROBOT_PORT) +".\n")
        sys.exit(1)

    session = app.session
    robot = robot.Robot(session, GPT_TOKEN, GPT_MODEL, ROBOT_IP)

    while True:
        input("Press enter to begin recording")

        # Start recording, and in the meantime take a couple pictures and add them to the chat
        robot.begin_record_audio("wav")
        image_paths = robot.take_picture(2, "jpg")
        for path in image_paths:
            robot.chat = openai_helpers.add_image_to_chat(robot.chat, path, "What you see when the user starts speaking.", role=openai_helpers.Roles.system.name)

        input("Press enter to stop recording.")

        # Stop the recording, take more pictures, transcribe and add the audio to the chat then the pictures
        # We take the pictures as the audio finishes but we add them to the end because they occurred after the user finished speaking.
        audio_file_paths = robot.finish_recording_audio()
        image_paths = robot.take_picture(2, "jpg")
        robot.chat = openai_helpers.transcribe_and_add_audio_to_chat(robot.chat, audio_file_paths[0], whisper_model, role=openai_helpers.Roles.user.name)


        for path in image_paths:
            robot.chat = openai_helpers.add_image_to_chat(robot.chat, path, "What you see when the user finishes speaking.", role=openai_helpers.Roles.system.name)
