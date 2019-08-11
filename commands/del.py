import main

class DelCommand:
    def __init__(self, *args):
        self.delete(*args)

    def delete(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length == 3:
                if not spl[1] in main.network.keys():
                    failure("No such network: %s" % spl[1])
                    return
                if not int(spl[2]) in main.network[spl[1]].relays.keys():
                    failure("No such relay: %s in network %s" % (spl[2], spl[1]))
                    return
                
                main.network[spl[1]].delete_relay(int(spl[2]))
                if spl[1]+spl[2] in main.ReactorPool.keys():
                    if spl[1]+spl[2] in main.FactoryPool.keys():
                        main.FactoryPool[spl[1]+spl[2]].stopTrying()
                    main.ReactorPool[spl[1]+spl[2]].disconnect()
                    if spl[1]+spl[2] in main.IRCPool.keys():
                        del main.IRCPool[spl[1]+spl[2]]
                    del main.ReactorPool[spl[1]+spl[2]]
                    del main.FactoryPool[spl[1]+spl[2]]
                success("Successfully removed bot: %s" % spl[1])
                main.saveConf("network")
                return
            else:
                incUsage("del")
                return
        else:
            incUsage(None)
