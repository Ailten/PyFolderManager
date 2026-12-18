import os
import re

# path camera folder.
pathCameraFolder = "path folder"

# loop on every files (no dir).
for fileFullName in [fileFullName for fileFullName in os.listdir(pathCameraFolder) if os.path.isfile(f"{pathCameraFolder}/{fileFullName}")]:

    # split name and extantion.
    fileName, fileExtantion = os.path.splitext(fileFullName)

    # extract type name (without number at end name).
    extractedTypeName = re.sub("[0-9]{0,}$", "", fileName)

    # make path to type folder , and create if not exist.
    pathTypeFolder = f"{pathCameraFolder}/{extractedTypeName}"
    if(not os.path.isdir(pathTypeFolder)):
        os.mkdir(pathTypeFolder)

    # get count of elements in type folder.
    countFiles = len(os.listdir(pathTypeFolder))

    # rename and move file in right place.
    os.rename(f"{pathCameraFolder}/{fileFullName}", f"{pathCameraFolder}/{extractedTypeName}/{countFiles}{fileExtantion}")

    # print.
    print(f"move : {fileFullName} -> {extractedTypeName}/{countFiles}{fileExtantion}")
    

