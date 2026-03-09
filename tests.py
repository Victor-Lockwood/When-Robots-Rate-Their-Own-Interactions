import robot
import file_helpers
import openai_helpers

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

def test_send_image(gpt_model, gpt_client, image_path):
    chat = []
    chat = openai_helpers.add_image_to_chat(chat, image_path, "This is a test of functionality.")
    _, message = openai_helpers.send_chat(chat, gpt_client, gpt_model)
    print(f"Received message: {message}")

def test_transcribe_and_send_audio(gpt_model, gpt_client, audio_path, whisper_model):
    chat = []
    chat = openai_helpers.transcribe_and_add_audio_to_chat(chat, audio_path, whisper_model)
    _, message = openai_helpers.send_chat(chat, gpt_client, gpt_model)
    print(f"Received message: {message}")