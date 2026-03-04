import qi
import sys
import os
import robot

# GPT Globals
GPT_TOKEN = os.getenv("OPENAI_API_KEY")
GPT_MODEL = "gpt-4o-audio-preview-2025-06-03"

# Robot Globals
ROBOT_IP = "192.168.1.125"
ROBOT_PORT = 9559

if __name__ == '__main__':
    # session = qi.Session()

    try:
        url = "tcp://" + ROBOT_IP + ":" + str(ROBOT_PORT)
        app = qi.Application(["SpeechrecTest", "--qi-url=" + url])
        app.start()
    except RuntimeError:
        print ("Can't connect to Naoqi at ip \"" + ROBOT_IP + "\" on port " + str(ROBOT_PORT) +".\n")
        sys.exit(1)

    session = app.session

    robot = robot.Robot(session, GPT_TOKEN, GPT_MODEL, ROBOT_IP)