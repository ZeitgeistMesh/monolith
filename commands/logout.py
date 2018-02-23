from core.main import *

class Logout:
    def __init__(self, register):
        register("logout", self.logout)

    def logout(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            obj.authed = False
            if obj.addr in MonitorPool:
                MonitorPool.remove(obj.addr)
            success("Logged out")
            return
        else:
            incUsage(None)
