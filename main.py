import time

import qi
import sys
import os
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

