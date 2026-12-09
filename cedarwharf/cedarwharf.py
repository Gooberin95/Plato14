"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.page import index


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    fraunces_500 = rx.asset("fonts/fraunces-500.woff2")
    fraunces_600 = rx.asset("fonts/fraunces-600.woff2")
    fraunces_700 = rx.asset("fonts/fraunces-700.woff2")
    fraunces_italic = rx.asset("fonts/fraunces-500-italic.woff2")
    outfit_400 = rx.asset("fonts/outfit-400.woff2")
    outfit_500 = rx.asset("fonts/outfit-500.woff2")
    outfit_600 = rx.asset("fonts/outfit-600.woff2")
    outfit_700 = rx.asset("fonts/outfit-700.woff2")
    return f"""
:root {{
  --site-photo: url("{photo}");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("{fraunces_500}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{fraunces_600}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url("{fraunces_700}") format("woff2");
}}
@font-face {{
  font-family: "Fraunces";
  font-style: italic;
  font-weight: 500;
  font-display: swap;
  src: url("{fraunces_italic}") format("woff2");
}}
@font-face {{
  font-family: "Outfit";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("{outfit_400}") format("woff2");
}}
@font-face {{
  font-family: "Outfit";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("{outfit_500}") format("woff2");
}}
@font-face {{
  font-family: "Outfit";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{outfit_600}") format("woff2");
}}
@font-face {{
  font-family: "Outfit";
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url("{outfit_700}") format("woff2");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#1F3D2B"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

app.add_page(
    index,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=(
        "Preview site for Cedarwharf Construction, a fictional Seattle general "
        "contractor. Remodels, additions, decks, and small commercial work."
    ),
)
