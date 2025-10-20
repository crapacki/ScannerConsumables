from cx_Freeze import setup, Executable

build_exe_options = {
    "packages" : ["streamlit","pandas","os","io","time","smtplib","pyautogui","datetime"],
    "include_files": ["icon.ico"],
}

executables = [
    Executable("ScannerConsumables.py", base= "Wing32GUI", icon="icon.ico")
]

setup(
    name="Scanner",
    version='1.1',
    description = "Scanner Consumables NRTC",
    options = {"build_exe": build_exe_options},
    executables=executables

)