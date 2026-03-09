import shutil

from datetime import datetime
import os
import paramiko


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

    # Setup file names and paths for image.  Prepare file name for local archival.
    # local_name_with_date = "capture_" + datetime.now().strftime("%m-%d-%Y-%H%M%S") + ".jpg"
    # local_name = "capture.jpg"
    # local_path = os.getcwd() + "\\" + local_name
    # local_path_with_date = os.getcwd() + "\\archived_images\\" + local_name_with_date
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

        print(f"File to retrieve: {file_to_retrieve}")
        sftp.get(file_to_retrieve, local_file_path)
        local_files.append(local_file_path)

    ssh.close()

    return local_files
    # # Copy the image and rename the copy.  This is for record keeping.
    # # capture.jpg is the working copy
    # shutil.copy(local_path, local_path_with_date)