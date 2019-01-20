import main

class Load:
    def __init__(self, register):
        register("load", self.load)

    def load(self, addr, authed, data, obj, spl, success, failure, info, incUsage, length):
        if authed:
            if length == 2:
                if spl[1] in main.filemap.keys():
                    main.loadConf(spl[1])
                    success("Loaded %s from %s" % (spl[1], main.filemap[spl[1]][0]))
                    return
                elif spl[1] == "all":
                    for i in main.filemap.keys():
                        main.loadConf(i)
                        success("Loaded %s from %s" % (i, main.filemap[i][0]))
                    return
                elif spl[1] == "list":
                    info(", ".join(main.filemap.keys()))
                    return
                else:
                    incUsage("load")
                    return
            else:
                incUsage("load")
                return
        else:
            incUsage(None)
