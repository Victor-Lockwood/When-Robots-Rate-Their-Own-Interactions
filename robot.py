from openai import OpenAI
import llm_helpers
import json
import csv
import os.path

class Robot(object):
    chat = []

    # Path Globals
    nao_audio_path = "/home/nao/recordings/recording.wav"
    nao_image_path = "/home/nao/recordings/"
    image_name = "capture"

    def __init__(self, session, claude_key, claude_model, ip):
        self.claude_helper = llm_helpers.ClaudeHelper(claude_key, claude_model)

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

    def exit(self, participant_id):
        """
        Exit procedures and questionnaire answering for the agent. Questionnaires are HRI-CUES, Godspeed and ROSAS.
        :param participant_id: ID of the current participant
        :return:
        """
        self.face_tracker.stopTracker()
        self.face_tracker.unregisterAllTargets()

        if self.sound_recorder.isRunning:
            self.sound_recorder.stopMicrophonesRecording()

        # Load the questionnaires
        hri_cues = ""
        godspeed = ""
        rosas = ""

        hri_cues_responses_path = "responses/robot_hri_cues_overall.csv"
        godspeed_responses_path = "responses/robot_godspeed_overall.csv"
        rosas_responses_path = "responses/robot_rosas_overall.csv"

        with open("questionnaires/hri-cues.txt") as f:
            hri_cues = f.read()

        with open("questionnaires/godspeed.txt") as f:
            godspeed = f.read()

        with open("questionnaires/rosas.txt") as f:
            rosas = f.read()

        acceptable = False
        msg_to_send = "The interaction is now over, please rate your interaction."
        received = None

        while not acceptable:

            try:
                self.claude_helper.add_to_chat(msg_to_send, role=llm_helpers.Roles.user.name)
                _, response = self.claude_helper.send_chat(True, cust_system_prompt=hri_cues)
                print("\n\n---- END OF INTERACTION ----")
                received = json.loads(response)
                acceptable = True
            except ValueError:
                msg_to_send = "The interaction is now over, please rate your interaction. Please be sure to make sure your response is parsable as json as-is, no code ticks or indication that it is JSON.  Do not apologize."

        hri_cues_scores = []

        # Add the headers if the CSV doesn't exist
        if not os.path.isfile(hri_cues_responses_path):
            hri_cues_scores.append(["participant_id","enjoyment", "satisfaction", "fun", "interesting", "strangeness"])

        hri_cues_scores.append([participant_id, received['enjoyment'], received['satisfaction'], received['fun'],
                                received['interesting'], received['strangeness']])

        # Write to the CSV
        with open(hri_cues_responses_path, "a", newline='') as f:
            writer = csv.writer(f)
            writer.writerows(hri_cues_scores)

        print(f"Finished HRI-CUES questionnaire. Robot responses saved to {hri_cues_responses_path}")

        acceptable = False
        msg_to_send = "The interaction is now over, please rate your interaction."

        while not acceptable:

            try:
                self.claude_helper.add_to_chat(msg_to_send, role=llm_helpers.Roles.user.name)
                _, response = self.claude_helper.send_chat(True, cust_system_prompt=godspeed)
                print("\n\n---- END OF INTERACTION ----")
                received = json.loads(response)
                acceptable = True
            except ValueError:
                msg_to_send = "The interaction is now over, please rate your interaction. Please be sure to make sure your response is parsable as json as-is, no code ticks or indication that it is JSON.  Do not apologize."

        godspeed_scores = []
        if not os.path.isfile(godspeed_responses_path):
            godspeed_scores.append(["participant_id", "fake", "machinelike", "unconscious", "artificial_anthro", "rigid",
                               "dead", "stagnant", "mechanical", "artificial_animacy", "inert", "apathetic",
                                "dislike", "unfriendly", "unkind", "unpleasant", "awful",
                                "incompetent", "ignorant", "irresponsible", "unintelligent", "foolish",
                                "anxious", "calm", "still"])

        godspeed_scores.append([participant_id, received['1'], received['2'], received['3'], received['4'], received['5'],
                            received['6'], received['7'], received['8'], received['9'], received['10'], received['11'],
                            received['12'], received['13'], received['14'], received['15'], received['16'],
                            received['17'], received['18'], received['19'], received['20'], received['21'],
                            received['22'], received['23'], received['24']])

        with open(godspeed_responses_path, "a", newline='') as f:
            writer = csv.writer(f)
            writer.writerows(godspeed_scores)

        print(f"Finished Godspeed questionnaire.  Robot responses saved to {godspeed_responses_path}")

        acceptable = False
        msg_to_send = "The interaction is now over, please rate your interaction."

        while not acceptable:

            try:
                self.claude_helper.add_to_chat(msg_to_send, role=llm_helpers.Roles.user.name)
                _, response = self.claude_helper.send_chat(True, cust_system_prompt=rosas)
                print("\n\n---- END OF INTERACTION ----")
                received = json.loads(response)
                acceptable = True
            except ValueError:
                msg_to_send = "The interaction is now over, please rate your interaction. Please be sure to make sure your response is parsable as json as-is, no code ticks or indication that it is JSON.  Do not apologize."

        rosas_scores = []
        if not os.path.isfile(rosas_responses_path):
            rosas_scores.append(["participant_id", "Happy", "Feeling", "Social", "Organic", "Compassionate", "Emotional", "Capable", "Responsive",
                        "Interactive", "Reliable", "Competent", "Knowledgeable", "Scary", "Strange", "Awkward", "Dangerous", "Awful", "Aggressive"])

        rosas_scores.append([participant_id, received["Happy"], received["Feeling"], received["Social"], received["Organic"], received["Compassionate"],
                         received["Emotional"], received["Capable"], received["Responsive"], received["Interactive"], received["Reliable"],
                         received["Competent"], received["Knowledgeable"], received["Scary"], received["Strange"], received["Awkward"],
                         received["Dangerous"], received["Awful"], received["Aggressive"]])

        with open(rosas_responses_path, "a", newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rosas_scores)

        print(f"Finished ROSAS questionnaire.  Robot responses saved to {rosas_responses_path}.")
        print("Finished all questionnaires.")