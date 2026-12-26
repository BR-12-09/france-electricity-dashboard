from dash import Dash, html

from src.components.footer import Footer
from src.components.header import Header
from src.components.navbar import Navbar

app = Dash(__name__, title="Production électrique en France · ESIEE Paris",
           assets_ignore=r"leaflet[.](js|css)$")
app.layout = html.Div([
    Header("Production électrique en France"),
    html.Main(Navbar()),
    Footer(),
])

if __name__ == "__main__":
    app.run(debug=False, port=8051)
