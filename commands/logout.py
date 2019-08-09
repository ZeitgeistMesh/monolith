import main

class LogoutCommand:
    def __init__(self, *args):
        self.logout(*args)

    def logout(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            obj.authed = False
            if obj.addr in main.MonitorPool:
                main.MonitorPool.remove(obj.addr)
            success("Logged out")
            return
        else:
            incUsage(None)
