from app.ui.styles import apply_theme
from app.ui.sidebar import render_sidebar
from app.ui.router import render_page

apply_theme()

page = render_sidebar()

render_page(page)