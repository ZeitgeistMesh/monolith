from klein import Klein


class API(object):
    """
    Our API webapp.
    """

    app = Klein()
    @app.route("/test", methods=["GET"])
    def hello(self, request):
        return "Hello"
