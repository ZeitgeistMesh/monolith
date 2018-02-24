from core.main import *

class List:
    def __init__(self, register):
        register("list", self.list)

    def list(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            poolMap = []
            for i in pool.keys():
                poolMap.append("Server: %s" % i)
                for x in pool[i].keys():
                    poolMap.append("    %s: %s" % (x, pool[i][x]))
                poolMap.append("\n")
            info("\n".join(poolMap))
            return
        else:
            incUsage(None)
