from app.ui.pages.home import render_home
from app.ui.pages.chat import render_chat
from app.ui.pages.documents import render_documents
from app.ui.pages.evaluation import render_evaluation
from app.ui.pages.architecture import render_architecture
from app.ui.pages.roadmap import render_roadmap
from app.ui.pages.settings import render_settings


def render_page(page: str):

    routes = {

        "🏠 Home": render_home,

        "💬 Chat": render_chat,

        "📄 Documents": render_documents,

        "📊 Evaluation": render_evaluation,

        "🏗 Architecture": render_architecture,

        "🗺 Roadmap": render_roadmap,

        "⚙ Settings": render_settings,

    }

    routes[page]()