from openai import OpenAI
import openai_helpers


class Robot(object):
    chat = []

    # Path Globals
    #TODO: Update these
    computer_audio_path = "audio/recording.wav"
    nao_audio_path = "/home/nao/recording.wav"

    nao_image_path = "/home/nao/recordings/"

    image_name = "capture"

    def __init__(self, session, token, model, ip):
        with open("systemprompt.txt") as f:
            chat = openai_helpers.add_to_chat(self.chat, f.read(), openai_helpers.Roles.system.name)

        # Init services
        self.motion_service = session.service("ALMotion")
        self.posture_service = session.service("ALRobotPosture")
        self.tts_service = session.service("ALTextToSpeech")
        self.sound_recorder = session.service("ALAudioDevice")

        # TODO: Untested: http://doc.aldebaran.com/2-4/naoqi/vision/alphotocapture.html#alphotocapture
        # http://doc.aldebaran.com/2-4/naoqi/vision/alphotocapture-api.html#ALPhotoCaptureProxy::takePicture__ssCR.ssCR
        self.photo_capture = session.service("ALPhotoCapture")