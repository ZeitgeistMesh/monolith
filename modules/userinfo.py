from core.main import *
from string import digits
#from utils.logging.log import *

def setWho(network, newObjects):
    network = "".join([x for x in network if not x in digits])
    if not network in wholist.keys():
        wholist[network] = {}
    for i in newObjects.keys():
        wholist[network][i] = newObjects[i]

    return

def setWhoSingle(network, nick, ident, host):
    network = "".join([x for x in network if not x in digits])

    if network in wholist.keys():
        if nick in wholist[network].keys():
            wholist[network][nick][1] = ident
            wholist[network][nick][2] = host
        else:
            wholist[network][nick] = [nick, ident, host, None, None, None]

def getWho(nick):
    result = {}
    for i in wholist.keys():
        for x in wholist[i].keys():
            if nick.lower() == x.lower():
                if not i in result.keys():
                    result[i] = []
                result[i].append(wholist[i][x])
    return result
