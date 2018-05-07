import main

class Msg:
    def __init__(self, register):
        register("msg", self.msg)

    def msg(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length >= 4:
                if not spl[1] in main.pool.keys():
                    failure("Name does not exist: %s" % spl[1])
                    return
                if not spl[1] in main.IRCPool.keys():
                    failure("Name has no instance: %s" % spl[1])
                    return
                if not spl[2] in main.IRCPool[spl[1]].channels:
                    info("Bot not on channel: %s" % spl[2])
                main.IRCPool[spl[1]].msg(spl[2], " ".join(spl[3:]))
                success("Sent %s to %s on %s" % (" ".join(spl[3:]), spl[2], spl[1]))
                return
            else:
                incUsage("msg")
                return
        else:
            incUsage(None)
