import robot
import os
import file_helpers
import llm_helpers
import whisper
import time
import questionnaire_handler

from dotenv import load_dotenv

def test_image_retrieval(robot: robot.Robot, robot_ip, robot_pass):
    """
    Makes sure taking a picture and retrieving it from the robot works.
    :param robot: Nao robot object.
    :param robot_ip: IP for the Nao.
    :param robot_pass: Password to log into the Nao.
    :return: None
    """
    robot.tts_service.say("Taking pictures...")
    extension = "jpg"
    photo_paths = robot.take_picture(3, extension)

    print(f"Photo paths: {photo_paths}")
    local_picture_paths = file_helpers.retrieve_files_from_robot(photo_paths, "capture", extension, robot_ip, robot_pass, True)

    print(f"Local picture paths: {local_picture_paths}")
    robot.tts_service.say("Pictures taken!")

def test_audio_retrieval(robot: robot.Robot, robot_ip, robot_pass):
    """
    Makes sure recording audio and retrieving the file works.
    :param robot: Nao robot object.
    :param robot_ip: IP for the Nao.
    :param robot_pass: Password to log into the Nao.
    :return: None
    """
    robot.tts_service.say("Beginning recording...")
    extension = "wav"
    robot.begin_record_audio(extension)
    time.sleep(5)
    audio_paths = robot.finish_recording_audio()
    local_audio_paths = file_helpers.retrieve_files_from_robot(audio_paths, "recording", extension, robot_ip, robot_pass, False)
    print(f"Local audio paths: {local_audio_paths}")
    robot.tts_service.say("Recording finished!")

def test_send_image(claude_helper: llm_helpers.ClaudeHelper, image_path):
    chat = claude_helper.add_image_to_chat(image_path, "This is a test of functionality.")
    _, message = claude_helper.send_chat()
    print(f"Received message: {message}")

def test_transcribe_and_send_audio(claude_helper: llm_helpers.ClaudeHelper, audio_path):
    whisper_model = whisper.load_model("base")

    chat, _ = claude_helper.transcribe_and_add_audio_to_chat(audio_path, whisper_model)
    _, message = claude_helper.send_chat()
    print(f"Received message: {message}")

def test_questionnaires():
    id = "test"
    questionnaire_handler.hri_cues(id)
    questionnaire_handler.ask_godspeed(id)
    questionnaire_handler.rosas(id)

def test_archive():
    participant_id = "test"
    is_start = True
    file_helpers.archive_images(participant_id, 1, is_start)

def main():
    load_dotenv()
    claude_model = "claude-opus-4-5"
    claude_key = os.getenv("ANTHROPIC_API_KEY")

    claude_helper = llm_helpers.ClaudeHelper(claude_key, claude_model)

    # test_send_image(claude_helper, "pictures/capture_0.jpg")
    # test_questionnaires()
    # test_transcribe_and_send_audio(claude_helper, "audio/recording_0.wav")
    test_archive()



if __name__ == '__main__':
    main()