import os
import paramiko
import shutil
import whisper

def retrieve_files_from_robot(file_paths: list, file_name, file_extension, robot_ip, robot_pass, is_image=True) -> list:
    """
    Retrieve the specified files from the robot and save them locally.
    :param file_paths: The paths to the files to be retrieved on the robot.
    :param file_name: The base name to save the file as.
    :param file_extension: Extension of with file, jpg or wav.  Do not include periods.
    :param robot_ip: IP of the robot.
    :param is_image: Whether an image is being retrieved.  If False, assumes audio.  Default is True.
    :return: A list of file paths to the locally saved files.
    """
    local_path = os.getcwd() + "/"

    if is_image:
        local_path = local_path + "pictures" + "/"
    else:
        local_path = local_path + "audio" + "/"

    # Grab the file with SFTP
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(robot_ip, username="nao", password=robot_pass)

    sftp = ssh.open_sftp()

    local_files = list()

    for idx, file_to_retrieve in enumerate(file_paths):
        local_file_path = f"{local_path}{file_name}_{idx}.{file_extension}"

        #print(f"File to retrieve: {file_to_retrieve}")
        sftp.get(file_to_retrieve, local_file_path)
        local_files.append(local_file_path)

    ssh.close()

    return local_files


def transcribe_audio(audio_path, whisper_model):
    result = whisper_model.transcribe(audio_path)
    transcription = result["text"]
    return transcription


def archive_images(participant_id, turn_no, is_start):
    dir_path = f"archive/{participant_id}"
    source_path = "pictures"

    if not(os.path.exists(dir_path)):
        os.makedirs(dir_path)

    files = os.listdir(source_path)

    counter = 0
    for file in files:
        filename = f"/{participant_id}_{turn_no}"
        if is_start:
            filename += f"_start{counter}.jpg"
        else:
            filename += f"_end{counter}.jpg"
        shutil.copy(source_path + "/" + file, dir_path + filename)
        counter += 1
