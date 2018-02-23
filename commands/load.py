from core.main import *

class Load:
    def __init__(self, register):
        register("load", self.load)

    def load(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length == 2:
                if spl[1] in filemap.keys():
                    loadConf(spl[1])
                    success("Loaded %s from %s" % (spl[1], filemap[spl[1]][0]))
                    return
                elif spl[1] == "all":
                    for i in filemap.keys():
                        loadConf(i)
                        success("Loaded %s from %s" % (i, filemap[i][0]))
                    return
                else:
                    incUsage("load")
                    return
            else:
                incUsage("load")
                return
        else:
            incUsage(None)
