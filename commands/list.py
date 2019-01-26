import main
from yaml import dump

class List:
    def __init__(self, *args):
        self.list(*args)

    def list(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            info(dump(main.pool))
            return
        else:
            incUsage(None)
