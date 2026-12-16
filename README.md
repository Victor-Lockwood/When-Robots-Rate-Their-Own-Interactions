# When Robots Rate Their Own Interactions
This code was created and used to conduct the in-situ experiment in "When Robots Rate Their Own Interactions: Engagement Validity and the Strangeness Failure".  The LLM used in this part of the study was Claude Sonnet 4.5.  The Whisper base model was used for transcription.

On startup, the user is asked to enter a participant ID.  The Nao introduces itself as Noah, and then the user is prompted to press enter to begin speaking and to press enter again when they are finished.  The transcription of what the user said along with pictures of what the robot currently sees (if applicable) are sent to Claude, and then the robot speaks Claude's response.  Images are saved to the `archive` folder for later analysis if desired.  The robot finishing speaking signals the end of the turn, and the user is asked to rate the interaction thus far.  Specifically, they are asked the following questions from the HRI-CUES paper (Irfan 2025):
```
Rate enjoyment on a scale of 1-5, where:
1. Very low enjoyment - Discomfort and/or frustration
2. Low enjoyment - Boredom or interaction failure
3. Neutral enjoyment - Politely keeping up the interaction
4. High enjoyment - Smooth and effortless interaction
5. Very high enjoyment - Immersion and/or deeper connection
```
```
Please rate the following on a scale of 1-5, with 5 being strongly agree and 1 being strongly disagree: 
1. I was satisfied with my conversation with the robot.
2. It was fun talking to the robot.
3. The conversation with the robot was interesting.
```

The LLM is asked the same questions.  The program carries on to the next turn, and this continues until the user types `exit` to finish the interaction.  Responses are recorded as CSVs and saved to the `responses` folder.

At the end of the interaction, the same questions are asked to rate the overall interaction, followed by the Godspeed (Bartneck et al. 2009) and RoSAS (Carpinella et al. 2017) questionnaires. The LLM also answers these questions.  All responses are saved to CSVs in the `responses` folder.

## Usage
`main.py` takes one commandline argument `-p` or `--pictures` to send pictures to the LLM (1) or omit pictures (0).  This code defaults to using pictures.

### Setup and Adjustments
- This code makes use of the Python 3 SDK for Nao ([qi](https://pypi.org/project/qi/)), which is only available for Python versions between 3.7 and 3.11 on Linux.  WSL can be used if you only have a Windows machine available.  There is no solution that I am aware of for Mac - you would have to build the library yourself.  This code was tested on Python 3.11 on WSL.
- You will need to make the following folders in the root directory: `responses`, `audio`, `pictures` and `archive`.  As they are empty at the start, I am unfortunately unable to add them.
- Change `ROBOT_IP` in `main.py` to your robot's IP (and `ROBOT_PORT` if applicable; 9559 is typically the default but newer Naos may deviate).
- Create environment variables called `ROBOT_PASS` with your Nao's password and `ANTHROPIC_API_KEY` with a valid API key to use Claude.

## Nao Chat Loop
If you are looking to use this code specifically for using the chat loop, I have created a better solution [here](https://github.com/Victor-Lockwood/Nao-Voice-Chat).  That repository uses realtime speech detection and transcription from the Nao's front mic stream to have a more natural conversation than the push-to-talk-esque solution presented here.  That code makes use of Ollama and local LLMs, so no API key is required.

# Citation
The associated paper can be found [here](https://ieeexplore.ieee.org/abstract/document/11714686). If you use this code in your own work, please cite us:
```
@INPROCEEDINGS{11714686,
  author={Lockwood, Victor and Mahmud, Hasan and Khojasteh, Mohammad Javad and David, Prabu and Heard, Jamison},
  booktitle={2026 IEEE 35th International Conference on Robot and Human Interactive Communication (RO-MAN)}, 
  title={When Robots Rate Their Own Interactions: Engagement Validity and the Strangeness Failure}, 
  year={2026},
  volume={},
  number={},
  pages={2259-2265},
  keywords={Large language models;Modeling;Robots;Printing;Generative Pre-trained transformer;Turning;Human-robot interaction;Grounding;Labeling;Context;human-robot interaction;large language models;interaction evaluation;social robots;questionnaire methodology},
  doi={10.1109/RO-MAN72286.2026.11714686}
}
```

# References
Bartneck, C., Kulić, D., Croft, E., & Zoghbi, S. (2009). Measurement instruments for the anthropomorphism, animacy, likeability, perceived intelligence, and perceived safety of robots. International journal of social robotics, 1(1), 71-81.

Carpinella, C. M., Wyman, A. B., Perez, M. A., & Stroessner, S. J. (2017, March). The robotic social attributes scale (RoSAS) development and validation. In Proceedings of the 2017 ACM/IEEE International Conference on human-robot interaction (pp. 254-262).

Irfan, B., Miniota, J., Thunberg, S., Lagerstedt, E., Kuoppamäki, S., Skantze, G., & Pereira, A. (2025). Human-robot interaction conversational user enjoyment scale (hri cues). IEEE Transactions on Affective Computing, 17(2), 1438-1453.

