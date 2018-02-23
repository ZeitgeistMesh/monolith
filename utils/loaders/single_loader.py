from os import listdir
from core.main import *
from utils.logging.log import *
import commands

def loadSingle(command, func):
    if command+".py" in listdir("commands"):
        try:
                if command in CommandMap.keys():
                    return "Cannot reload modules"
                else:
                    className = command.capitalize()
                    __import__("commands.%s" % command)
                    eval("commands.%s.%s(func)" % (command, className))
                return True
        except Exception as err:
            return err
