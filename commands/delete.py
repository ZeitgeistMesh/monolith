import main

class Delete:
    def __init__(self, register):
        register("del", self.delete)

    def delete(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length == 2:
                if not spl[1] in main.pool.keys():
                    failure("Name does not exist: %s" % spl[1])
                    return
                del main.pool[spl[1]]
                if spl[1] in main.ReactorPool.keys():
                    if spl[1] in main.FactoryPool.keys():
                        main.FactoryPool[spl[1]].stopTrying()
                    main.ReactorPool[spl[1]].disconnect()
                    if spl[1] in main.IRCPool.keys():
                        del main.IRCPool[spl[1]]
                    del main.ReactorPool[spl[1]]
                    del main.FactoryPool[spl[1]]
                success("Successfully removed bot: %s" % spl[1])
                main.saveConf("pool")
                return
            else:
                incUsage("del")
                return
        else:
            incUsage(None)
