import os.path
import csv

def ask_godspeed(participant_id):
    godspeed_responses_path = "responses/human_godspeed_overall.csv"

    print("Please rate your impression of the robot on these scales: ")
    print("\nANTHROPOMORPHISM")
    fake = input("1. Fake             1 2 3 4 5       Natural\n")
    machinelike = input("2. Machinelike      1 2 3 4 5       Humanlike\n")
    unconscious = input ("3. Unconscious      1 2 3 4 5       Conscious\n")
    artificial1 = input("4. Artificial       1 2 3 4 5       Lifelike\n")
    rigid = input("5. Moving rigidly   1 2 3 4 5       Moving elegantly\n")

    print("\nANIMACY")
    dead = input("6. Dead             1 2 3 4 5       Alive\n")
    stagnant = input("7. Stagnant         1 2 3 4 5       Lively\n")
    mechanical = input("8. Mechanical       1 2 3 4 5       Organic\n")
    artificial2 = input("9. Artificial       1 2 3 4 5       Lifelike\n")
    inert = input("10. Inert           1 2 3 4 5       Interactive\n")
    apathetic = input("11. Apathetic       1 2 3 4 5       Responsive\n")

    print("LIKEABILITY")
    dislike = input("12. Dislike         1 2 3 4 5       Like\n")
    unfriendly = input("13. Unfriendly      1 2 3 4 5       Friendly\n")
    unkind = input("14. Unkind          1 2 3 4 5       Kind\n")
    unpleasant = input("15. Unpleasant      1 2 3 4 5       Pleasant\n")
    awful = input("16. Awful           1 2 3 4 5       Nice\n")

    print("\nPERCEIVED INTELLIGENCE")
    incompetent = input("17. Incompetent     1 2 3 4 5       Competent\n")
    ignorant = input("18. Ignorant        1 2 3 4 5       Knowledgeable\n")
    irresponsible = input("19. Irresponsible   1 2 3 4 5       Responsible\n")
    unintelligent = input("20. Unintelligent   1 2 3 4 5       Intelligent\n")
    foolish = input("21. Foolish         1 2 3 4 5       Sensible\n")

    print("\nPERCEIVED SAFETY")
    anxious = input("22. Anxious         1 2 3 4 5       Relaxed\n")
    calm = input("23. Calm            1 2 3 4 5       Agitated\n")
    still = input("24. Still           1 2 3 4 5       Surprised\n")

    godspeed_scores = []
    if not os.path.isfile(godspeed_responses_path):
        godspeed_scores.append(["participant_id", "fake", "machinelike", "unconscious", "artificial_anthro", "rigid",
                                "dead", "stagnant", "mechanical", "artificial_animacy", "inert", "apathetic",
                                "dislike", "unfriendly", "unkind", "unpleasant", "awful",
                                "incompetent", "ignorant", "irresponsible", "unintelligent", "foolish",
                                "anxious", "calm", "still"])

    godspeed_scores.append([participant_id, fake, machinelike, unconscious, artificial1, rigid,
                            dead, stagnant, mechanical, artificial2, inert, apathetic,
                            dislike, unfriendly, unkind, unpleasant, awful,
                            incompetent, ignorant, irresponsible, unintelligent, foolish,
                            anxious, calm, still])

    with open(godspeed_responses_path, "a", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(godspeed_scores)

    print("End of Godspeed questionnaire for participant.")

def hri_cues(participant_id):
    hri_cues_responses_path = "responses/human_hri_cues_overall.csv"

    print("Use the following to rate the overall interaction.")

    enjoyment = input("Rate enjoyment on a scale of 1-5, where:\n"
                      "1. Very low enjoyment - Discomfort and/or frustration\n"
                      "2. Low enjoyment - Boredom or interaction failure\n"
                      "3. Neutral enjoyment - Politely keeping up the interaction\n"
                      "4. High enjoyment - Smooth and effortless interaction\n"
                      "5. Very high enjoyment - Immersion and/or deeper connection\n")

    print("You will also be asked to rate the following on a scale of 1-5, with 5 being strongly agree and 1 being strongly disagree:")
    satisfaction = input("1. I was satisfied with my conversation with the robot.\n")
    fun = input("2. It was fun talking to the robot.\n")
    interesting = input("3. The conversation with the robot was interesting.\n")
    strange = input("4. It felt strange talking to the robot.\n")

    hri_cues_scores = []

    # Add the headers if the CSV doesn't exist
    if not os.path.isfile(hri_cues_responses_path):
        hri_cues_scores.append(["participant_id", "enjoyment", "satisfaction", "fun", "interesting", "strangeness"])

    hri_cues_scores.append([participant_id, enjoyment, satisfaction, fun,
                            interesting, strange])

    # Write to the CSV
    with open(hri_cues_responses_path, "a", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(hri_cues_scores)

    print("End of HRI-CUES questionnaire for participant.")

def rosas(participant_id):
    rosas_responses_path = "responses/human_rosas_overall.csv"

    print("Using the scale provided, how closely are the words below associated with the robot?")

    print("Use a scale from 1 = definitely not associated to 9 = definitely associated\n")
    happy = input("Happy\n")
    feeling = input("Feeling\n")
    social = input("Social\n")
    organic = input("Organic\n")
    compassionate = input("Compassionate\n")
    emotional = input("Emotional\n")
    capable = input("Capable\n")
    responsive = input("Responsive\n")
    interactive = input("Interactive\n")
    reliable = input("Reliable\n")
    competent = input("Competent\n")
    knowledgeable = input("Knowledgeable\n")
    scary = input("Scary\n")
    strange = input("Strange\n")
    awkward = input("Awkward\n")
    dangerous = input("Dangerous\n")
    awful = input("Awful\n")
    aggressive = input("Aggressive\n")

    rosas_scores = []
    if not os.path.isfile(rosas_responses_path):
        rosas_scores.append(
            ["participant_id", "Happy", "Feeling", "Social", "Organic", "Compassionate", "Emotional", "Capable",
             "Responsive",
             "Interactive", "Reliable", "Competent", "Knowledgeable", "Scary", "Strange", "Awkward", "Dangerous",
             "Awful", "Aggressive"])

    rosas_scores.append(
        [participant_id, happy, feeling, social, organic,
         compassionate,
         emotional, capable, responsive, interactive,
         reliable,
         competent, knowledgeable, scary, strange, awkward,
         dangerous, awful, aggressive])

    with open(rosas_responses_path, "a", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(rosas_scores)

    print("End of ROSAS questionnaire for participant.")