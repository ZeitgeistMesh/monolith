import main

class Get:
    def __init__(self, register):
        register("get", self.get)

    def get(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length == 3:
                if not spl[1] in main.pool.keys():
                    failure("Name does not exist: %s" % spl[1])
                    return
                if not spl[1] in main.IRCPool.keys():
                    failure("Name has no instance: %s" % spl[1])
                    return
                info(str(main.IRCPool[spl[1]].get(spl[2])))
                return
            else:
                incUsage("get")
                return
        else:
            incUsage(None)
