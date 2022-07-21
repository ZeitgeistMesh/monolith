import main
from utils.logging.log import *
from utils.logging.send import *


def parseCommand(addr, authed, data):
    # call command modules with: (addr, authed, data, spl, success, failure, info, incUsage, length)
    spl = data.split()
    if addr in main.connections.keys():
        obj = main.connections[addr]
    else:
        warn("Got connection object with no instance in the address pool")
        return

    success = lambda data: sendSuccess(addr, data)
    failure = lambda data: sendFailure(addr, data)
    info = lambda data: sendInfo(addr, data)

    incUsage = lambda mode: incorrectUsage(addr, mode)
    length = len(spl)
    if len(spl) > 0:
        cmd = spl[0]
    else:
        failure("No text was sent")
        return
    if spl[0] in main.CommandMap.keys():
        main.CommandMap[spl[0]](
            addr, authed, data, obj, spl, success, failure, info, incUsage, length
        )
        return
    incUsage(None)
    return
