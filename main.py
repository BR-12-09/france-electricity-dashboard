# Imports
import dash
from dash import html

from src.components.header import Header
from src.components.navbar import Navbar
from src.components.footer import Footer

# Création de l'instance de la classe Dash
app = dash.Dash(__name__, suppress_callback_exceptions=True)

# Création du layout du dashboard avec le Navbar et le Footer
app.layout = html.Div([
    Navbar(),
    Footer()
])

# Lancer l'application
if __name__ == '__main__':
    app.run_server(debug=True, port=8051)