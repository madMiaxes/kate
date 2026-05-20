import os
import sys
from config import config

def create_exe():
    os.system('pyinstaller --onefile --name Elearning --distpath . --specpath . run.py')

if __name__ == '__main__':
    create_exe()