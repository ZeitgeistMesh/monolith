def deliverRelayCommands(num, relayCommands, user=None, stage2=None):
    keyFN = main.certPath + main.config["Key"]
    certFN = main.certPath + main.config["Certificate"]
    contextFactory = DefaultOpenSSLContextFactory(keyFN.encode("utf-8", "replace"), certFN.encode("utf-8", "replace"))
    bot = IRCBotFactory(net=None, num=num, relayCommands=relayCommands, user=user, stage2=stage2)
    host, port = getRelay(num)
    rct = reactor.connectSSL(host, port, bot, contextFactory)