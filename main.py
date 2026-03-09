import time

import qi
import sys
import os
import robot
import file_helpers

from dotenv import load_dotenv


if __name__ == '__main__':
    load_dotenv()

    # GPT Globals
    GPT_TOKEN = os.getenv("OPENAI_API_KEY")
    GPT_MODEL = "gpt-4o-audio-preview-2025-06-03"

    # Robot Globals
    ROBOT_IP = "192.168.1.125"
    ROBOT_PORT = 9559
    ROBOT_PASS = os.getenv("ROBOT_PASS")

    try:
        url = "tcp://" + ROBOT_IP + ":" + str(ROBOT_PORT)
        app = qi.Application(["SpeechrecTest", "--qi-url=" + url])
        app.start()
    except RuntimeError:
        print ("Can't connect to Naoqi at ip \"" + ROBOT_IP + "\" on port " + str(ROBOT_PORT) +".\n")
        sys.exit(1)

    session = app.session

    robot = robot.Robot(session, GPT_TOKEN, GPT_MODEL, ROBOT_IP)

    # robot.tts_service.say("Taking pictures...")
    # extension = "jpg"
    # photo_paths = robot.take_picture(3, extension)
    #
    # print(f"Photo paths: {photo_paths}")
    # local_picture_paths = file_helpers.retrieve_files_from_robot(photo_paths, "capture", extension, ROBOT_IP, ROBOT_PASS, True)
    #
    # print(f"Local picture paths: {local_picture_paths}")
    # robot.tts_service.say("Pictures taken!")

    robot.tts_service.say("Beginning recording...")
    extension = "wav"
    robot.begin_record_audio(extension)
    time.sleep(5)
    audio_paths = robot.finish_recording_audio()
    local_audio_paths = file_helpers.retrieve_files_from_robot(audio_paths, "recording", extension, ROBOT_IP, ROBOT_PASS, False)
    print(f"Local audio paths: {local_audio_paths}")
    robot.tts_service.say("Recording finished!")