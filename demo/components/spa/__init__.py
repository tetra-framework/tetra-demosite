from tetra import Component, public
from tetra.components.default.router import Router
from tetra.router import route


class AppRouter(Router):
    routes = [
        route("/app/", "spa.Home"),
        route("/app/about/", "spa.About"),
    ]


class Home(Component):
    template = "<div><h1>Home Page</h1><p>Welcome to our SPA!</p></div>"


class About(Component):

    @public
    def redirect(self):
        self.client._redirect("/")

    # language=html
    template = """
    <div>
      <h1>About Us</h1>
      <p>We love Tetra!</p>
      <button @click="redirect()" class='btn'>redirect</button>
    </div>
    """
