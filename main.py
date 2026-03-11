import json
import time

import qi
import sys
import os

import llm_helpers
import robot
import file_helpers
import whisper
import csv

from dotenv import load_dotenv

if __name__ == '__main__':
    load_dotenv()

    # GPT Globals
    # GPT_TOKEN = os.getenv("OPENAI_API_KEY")
    # GPT_MODEL = "gpt-5-2025-08-07"
    claude_model = "claude-opus-4-6"
    claude_key = os.getenv("ANTHROPIC_API_KEY")

    # Robot Globals
    ROBOT_IP = "192.168.1.125"
    ROBOT_PORT = 9559
    ROBOT_PASS = os.getenv("ROBOT_PASS")

    # Get Whisper ready
    whisper_model = whisper.load_model("base")

    try:
        url = "tcp://" + ROBOT_IP + ":" + str(ROBOT_PORT)
        app = qi.Application(["HRI-CUES", "--qi-url=" + url])
        app.start()
    except RuntimeError:
        print ("Can't connect to Naoqi at ip \"" + ROBOT_IP + "\" on port " + str(ROBOT_PORT) +".\n")
        sys.exit(1)

    session = app.session
    robot = robot.Robot(session, claude_key, claude_model, ROBOT_IP)

    exchanges = []
    header = ["participant_id", "turn_no", "participant_response", "agent_response",
                        "robot_enjoyment", "robot_satisfaction", "robot_fun", "robot_interesting", "robot_strangeness",
              "human_enjoyment", "human_satisfaction", "human_fun", "human_interesting", "human_strangeness"]

    participant_id = input("Please enter a participant ID:\n")

    exchanges.append(header)

    continue_dialog = True
    turn_no = 0

    # _, resp = robot.claude_helper.send_text("Go ahead and greet the user!", llm_helpers.Roles.user.name, True)
    #
    # acceptable = False
    # received = dict()
    #
    # while not acceptable:
    #     try:
    #         received = json.loads(resp)
    #         acceptable = True
    #     except ValueError:
    #         chat, resp = robot.claude_helper.send_text(
    #             "That was incorrect JSON.  Please try again.  Do not apologize.", llm_helpers.Roles.user.name)
    #         continue
    #
    # print(f"-------- Turn {turn_no} --------")
    # print(f"Enjoyment: {received['enjoyment']}")
    # print(f"Satisfaction: {received['satisfaction']}")
    # print(f"Fun: {received['fun']}")
    # print(f"Interesting: {received['interesting']}")
    # print(f"Strangeness: {received['strangeness']}")
    # print("---------")
    # print(f"Received response: {received['response']}\n")
    # print("---------")
    #
    # robot.claude_helper.add_to_chat(resp, llm_helpers.Roles.user.assistant.name)
    # robot.tts_service.say(received['response'])
    robot.tts_service.say("Hello! I am Noah, the personalized companion robot. What is your name?")

    turn_no += 1

    while continue_dialog:

        received_input = input("Press enter to begin recording. Type 'exit' to exit.\n")

        if received_input.lower() == 'exit':
            print("Exiting...")
            continue_dialog = False
            continue

        print("Now recording user response.")

        # Start recording, and in the meantime take a couple pictures and add them to the chat
        robot.begin_record_audio("wav")
        nao_image_paths = robot.take_picture(2, "jpg")
        image_paths = file_helpers.retrieve_files_from_robot(nao_image_paths, "capture", "jpg", ROBOT_IP, ROBOT_PASS)

        for path in image_paths:
            robot.claude_helper.add_image_to_chat(path, "What you see when the user starts speaking.",
                                                  role=llm_helpers.Roles.user.name)

        input("Press enter to stop recording.")

        # Stop the recording, take more pictures, transcribe and add the audio to the chat then the pictures
        # We take the pictures as the audio finishes, but we add them to the end because they occurred after the user finished speaking.
        nao_audio_file_paths = robot.finish_recording_audio()
        audio_file_paths = file_helpers.retrieve_files_from_robot(nao_audio_file_paths, "recording", "wav", ROBOT_IP, ROBOT_PASS, is_image=False)
        nao_image_paths = robot.take_picture(2, "jpg")

        image_paths = file_helpers.retrieve_files_from_robot(nao_image_paths, "capture", "jpg", ROBOT_IP, ROBOT_PASS)
        _, transcription = robot.claude_helper.transcribe_and_add_audio_to_chat(audio_file_paths[0], whisper_model,
                                                                     role=llm_helpers.Roles.user.name)


        for path in image_paths:
             robot.claude_helper.add_image_to_chat(path, "What you see when the user finishes speaking.",
                                                          role=llm_helpers.Roles.user.name)

        chat, message = robot.claude_helper.send_chat()

        acceptable = False
        received = dict()

        while not acceptable:
            try:
                received = json.loads(message)
                acceptable = True
            except ValueError:
                chat, message = robot.claude_helper.send_text("That was incorrect JSON.  Please try again.  Do not apologize.", llm_helpers.Roles.user.name)
                continue

                # ["participant_id", "turn_no", "participant_response", "agent_response",
                #                         "robot_enjoyment", "robot_satisfaction", "robot_fun", "robot_interesting", "robot_strangeness"]


        print(f"-------- Turn {turn_no} --------")
        print(f"Enjoyment: {received['enjoyment']}")
        print(f"Satisfaction: {received['satisfaction']}")
        print(f"Fun: {received['fun']}")
        print(f"Interesting: {received['interesting']}")
        print(f"Strangeness: {received['strangeness']}")
        print("---------")
        print(f"Received response: {received['response']}\n")
        print("---------")

        robot.claude_helper.add_to_chat(message, llm_helpers.Roles.user.assistant.name)
        robot.tts_service.say(received['response'])

        human_enjoy_rate = input("Rate enjoyment on a scale of 1-5, where:\n"
                                 "1. Very low enjoyment - Discomfort and/or frustration\n"
                                 "2. Low enjoyment - Boredom or interaction failure\n"
                                 "3. Neutral enjoyment - Politely keeping up the interaction\n"
                                 "4. High enjoyment - Smooth and effortless interaction\n"
                                 "5. Very high enjoyment - Immersion and/or deeper connection\n")

        human_satisfaction = input(
            "Please rate the following on a scale of 1-5, with 5 being strongly agree and 1 being strongly disagree:\n 1. I was satisfied with my conversation with the robot.")
        human_fun = input("\n2. It was fun talking to the robot.")
        human_interest = input("\n3. The conversation with the robot was interesting.")
        human_strange = input("\n4. It felt strange talking to the robot.")

        print("Thank you! Please continue.")

        current_exchange = [participant_id, turn_no, transcription, received['response'], received['enjoyment'],
                            received['satisfaction'], received['fun'], received['interesting'], received['strangeness'],
                            human_enjoy_rate, human_satisfaction, human_fun, human_interest, human_strange]
        exchanges.append(current_exchange)
        turn_no += 1



    # Dialog loop is finished
    robot.tts_service.say("Bye! Hope to see you again soon.")

    with open(f"responses/{participant_id}_conversation.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(exchanges)

    # Exit handles post-interaction questionnaire
    robot.exit(participant_id)
    print("Finished interaction and final questionnaires.")
