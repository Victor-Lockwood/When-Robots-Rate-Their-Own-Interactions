from openai import OpenAI
import openai_helpers


class Robot(object):
    chat = []

    # Path Globals
    nao_audio_path = "/home/nao/recordings/recording.wav"
    nao_image_path = "/home/nao/recordings/"
    image_name = "capture"

    def __init__(self, session, token, model, ip):
        with open("systemprompt.txt") as f:
            self.chat = openai_helpers.add_to_chat(self.chat, f.read(), openai_helpers.Roles.system.name)

        self.client = OpenAI(api_key=token)

        # Init services
        self.motion_service = session.service("ALMotion")
        self.posture_service = session.service("ALRobotPosture")
        self.tts_service = session.service("ALTextToSpeech")
        self.sound_recorder = session.service("ALAudioDevice")

        # Sometimes this accidentally gets left on if the main program quits
        if self.sound_recorder.isRunning:
            self.sound_recorder.stopMicrophonesRecording()

        # Photo capture and sound recording
        self.photo_capture = session.service("ALPhotoCapture")
        self.audio_recorder = session.service("ALAudioRecorder")

        # Track the face - helps keep the user in frame
        self.face_tracker = session.service("ALTracker")
        self.face_tracker.registerTarget("Face", 1)
        self.face_tracker.setMode("Head")
        self.face_tracker.track("Face")

    def take_picture(self, n_images, extension):
        self.photo_capture.setResolution(2) # Sets to VGA res, which I believe is the highest we can go
        self.photo_capture.setPictureFormat(extension)
        photo_paths = self.photo_capture.takePictures(n_images, self.nao_image_path, self.image_name)
        return photo_paths[0]

    def begin_record_audio(self, extension):
        self.audio_recorder.startMicrophonesRecording(self.nao_audio_path, extension, 16000, [1, 1, 1, 1])

    def finish_recording_audio(self):
        self.audio_recorder.stopMicrophonesRecording()
        return [self.nao_audio_path]

    def exit(self):
        self.face_tracker.stopTracker()
        self.face_tracker.unregisterAllTargets()

        if self.sound_recorder.isRunning:
            self.sound_recorder.stopMicrophonesRecording()