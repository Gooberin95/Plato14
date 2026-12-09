"""Single scrolling page for the Cedarwharf preview."""

import reflex as rx

from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FACTS,
    FORM_NOTE,
    FOOTER_NOTE,
    GALLERY,
    HERO,
    NEIGHBORHOODS,
    PROJECT_TYPES,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
    TIMELINES,
)
from cedarwharf.keys import bind_keys
from cedarwharf.mode import STATIC

if STATIC:
    from cedarwharf.browser import (
        CLIENT_VARS,
        caption,
        close_lightbox,
        close_menu,
        count_label,
        gallery_index,
        gallery_next,
        gallery_prev,
        lightbox_open,
        menu_open,
        open_lightbox,
        quote_error,
        quote_submitted,
        quote_thanks,
        reset_quote,
        show_photo,
        submit_quote,
        toggle_menu,
    )
else:
    from cedarwharf.state import SiteState

    CLIENT_VARS = ()
    menu_open = SiteState.menu_open
    toggle_menu = SiteState.toggle_menu
    close_menu = SiteState.close_menu
    gallery_index = SiteState.gallery_index
    gallery_prev = SiteState.gallery_prev
    gallery_next = SiteState.gallery_next
    lightbox_open = SiteState.lightbox_open
    open_lightbox = SiteState.open_lightbox
    close_lightbox = SiteState.close_lightbox
    quote_submitted = SiteState.submitted
    quote_error = SiteState.error
    quote_thanks = SiteState.thanks
    reset_quote = SiteState.reset_quote
    submit_quote = SiteState.submit_quote
    show_photo = SiteState.show_photo
    caption = SiteState.gallery_caption
    count_label = SiteState.gallery_count


def _flag(var):
    return var if not STATIC else var.value


def _fire(handler):
    return handler if not STATIC else handler()


def _photo(photo: dict) -> str:
    return rx.asset(photo["file"])


def _jump(href: str):
    """Scroll to an on-page target, then close the mobile menu.

    The menu state update re-renders the link, which can cancel the browser's
    own hash navigation. Scrolling in the click handler runs first.
    """
    target = href[1:] if href.startswith("#") else ""
    events = []
    if target:
        events.append(
            rx.call_script(
                "(() => {"
                f"const id = {target!r};"
                "const go = () => {"
                "const behavior = window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';"
                "if (id === 'top') { window.scrollTo({top: 0, behavior: behavior}); return; }"
                "const el = document.getElementById(id);"
                "if (el) el.scrollIntoView({behavior: behavior, block: 'start'});"
                "};"
                # The mobile menu closes in the same click. That re-render can
                # drop the first scroll, so repeat it once the menu is gone.
                "go();"
                "setTimeout(go, 60);"
                "})()"
            )
        )
    events.append(_fire(close_menu))
    return events


def _nav_link(label: str, href: str, quote: bool = False) -> rx.Component:
    class_name = "dock-link dock-link-quote" if quote else "dock-link"
    return rx.el.a(
        label,
        href=href,
        class_name=class_name,
        on_click=_jump(href),
    )


def _chevron(points_left: bool) -> rx.Component:
    path = "M14 6 L8 12 L14 18" if points_left else "M10 6 L16 12 L10 18"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="2",
            stroke_linecap="round",
            stroke_linejoin="round",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _btn(label: str, href: str, kind: str) -> rx.Component:
    props = {"on_click": _jump(href)} if href.startswith("#") else {}
    return rx.el.a(label, href=href, class_name=f"btn btn-{kind}", **props)


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value="", disabled=True),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def _heading(kicker: str, title: str, lede: str | None = None, title_id: str = "") -> rx.Component:
    title_props = {"class_name": "section-title"}
    if title_id:
        title_props["id"] = title_id
    children = [
        rx.el.p(kicker, class_name="kicker"),
        rx.el.h2(title, **title_props),
    ]
    if lede:
        children.append(rx.el.p(lede, class_name="lede"))
    return rx.el.div(*children, class_name="section-head")


def dock() -> rx.Component:
    open_flag = _flag(menu_open)
    return rx.el.nav(
        rx.el.a(
            rx.el.span(BUSINESS["mark"], class_name="dock-mark", aria_hidden="true"),
            rx.el.span(
                rx.el.span(BUSINESS["short"], class_name="dock-short"),
                rx.el.span(BUSINESS["trade"], class_name="dock-trade"),
                class_name="dock-words",
            ),
            href="#top",
            class_name="dock-brand",
            aria_label=f"{BUSINESS['name']}, back to top",
            on_click=_jump("#top"),
        ),
        rx.el.div(
            _nav_link("Services", "#services"),
            _nav_link("Work", "#work"),
            _nav_link("Reviews", "#reviews"),
            _nav_link("Area", "#area"),
            _nav_link("Gallery", "#gallery"),
            _nav_link("About", "#about"),
            _nav_link("Quote", "#quote", quote=True),
            id="site-menu",
            class_name=rx.cond(open_flag, "dock-links is-open", "dock-links"),
        ),
        rx.el.button(
            rx.el.span(class_name="burger", aria_hidden="true"),
            rx.el.span(rx.cond(open_flag, "Close", "Menu")),
            type="button",
            class_name="dock-toggle",
            aria_label=rx.cond(open_flag, "Close menu", "Open menu"),
            aria_expanded=open_flag,
            aria_controls="site-menu",
            on_click=_fire(toggle_menu),
        ),
        class_name="dock",
        aria_label="Page sections",
    )


def _quote_form() -> rx.Component:
    return rx.el.form(
        rx.cond(
            _flag(quote_error) != "",
            rx.el.p(
                _flag(quote_error),
                class_name="form-error",
                role="alert",
            ),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field(
                "Email",
                "email",
                type="email",
                auto_complete="email",
                max_length=120,
            ),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="3",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note", id="form-note"),
        rx.el.button(
            "Request a quote",
            class_name="btn btn-forest btn-block",
            **(
                {"type": "submit"}
                if not STATIC
                else {"type": "button", "on_click": submit_quote()}
            ),
        ),
        id="quote-form",
        class_name="quote-form",
        no_validate=True,
        aria_describedby="form-note",
        **({} if STATIC else {"on_submit": submit_quote}),
    )


def _confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.span("✓", class_name="confirm-mark", aria_hidden="true"),
        rx.el.p("Request received", class_name="kicker confirm-kicker"),
        rx.el.p(
            _flag(quote_thanks),
            class_name="confirm-copy",
            role="status",
        ),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="btn btn-forest",
            on_click=_fire(reset_quote),
        ),
        class_name="confirm",
    )


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    BUSINESS["name"],
                    rx.el.span(class_name="wordmark-rule", aria_hidden="true"),
                    class_name="wordmark",
                ),
                rx.el.p(HERO["eyebrow"], class_name="hero-kicker"),
                rx.el.h1(
                    rx.el.span(HERO["title_lead"], class_name="h1-line"),
                    rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
                    id="hero-title",
                ),
                rx.el.p(HERO["sub"], class_name="hero-sub"),
                rx.el.div(
                    _btn(
                        f"Call {BUSINESS['phone_display']}",
                        f"tel:{BUSINESS['phone_tel']}",
                        "sand",
                    ),
                    _btn("See services", "#services", "forest"),
                    class_name="hero-actions",
                ),
                rx.el.p(
                    "Call if the job is already moving. The form is for everything else.",
                    class_name="hero-note",
                ),
                rx.el.ul(
                    *[
                        rx.el.li(
                            rx.el.span(number, class_name="fact-num"),
                            rx.el.span(
                                rx.el.span(title, class_name="fact-title"),
                                rx.el.span(body, class_name="fact-body"),
                            ),
                        )
                        for number, title, body in FACTS
                    ],
                    class_name="fact-list",
                ),
                class_name="hero-copy",
            ),
            rx.el.div(
                rx.el.p("Request a quote", class_name="kicker"),
                rx.el.h2("Tell us the job", class_name="quote-title", id="quote-title"),
                rx.el.p(
                    "Share the neighborhood, the rough budget, and what you want done. "
                    "A real site would put this in front of the estimator. This one stops on the page.",
                    class_name="quote-lede",
                ),
                rx.cond(
                    _flag(quote_submitted),
                    _confirmation(),
                    _quote_form(),
                ),
                id="quote",
                class_name="quote-card",
            ),
            class_name="hero-split",
        ),
        id="top",
        class_name="hero",
        aria_labelledby="hero-title",
    )


def services() -> rx.Component:
    return rx.el.section(
        _heading(
            "Services",
            "What we build",
            "Most of the work is houses. Some of it is a tenant space or a shop office. If it needs a permit and a crew, ask.",
            "services-title",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.span(f"{index:02d}", class_name="service-num"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="inset-card service-card",
                )
                for index, item in enumerate(SERVICES, start=1)
            ],
            class_name="service-grid",
        ),
        id="services",
        class_name="section-card",
        aria_labelledby="services-title",
    )


def work() -> rx.Component:
    return rx.el.section(
        _heading(
            "Featured work",
            "Jobs in this tone",
            "Sample projects for this preview, so you can see how a finished job would read. Swap in your own.",
            "work-title",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.p(item["where"], class_name="project-where"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="inset-card project-card",
                )
                for item in PROJECTS
            ],
            class_name="project-grid",
        ),
        id="work",
        class_name="section-card",
        aria_labelledby="work-title",
    )


def reviews() -> rx.Component:
    return rx.el.section(
        _heading(
            "Reviews",
            "How the work gets described",
            "Sample comments for this preview. They are not quotes from real customers.",
            "reviews-title",
        ),
        rx.el.div(
            *[
                rx.el.figure(
                    rx.el.blockquote(rx.el.p(item["quote"])),
                    rx.el.figcaption(
                        rx.el.span(item["name"], class_name="review-name"),
                        rx.el.span(item["where"], class_name="review-where"),
                    ),
                    class_name="inset-card review",
                )
                for item in REVIEWS
            ],
            class_name="review-grid",
        ),
        id="reviews",
        class_name="section-card",
        aria_labelledby="reviews-title",
    )


def area() -> rx.Component:
    return rx.el.section(
        _heading(
            "Service area",
            "Seattle and close-in",
            "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods a short drive away. Farther out, ask.",
            "area-title",
        ),
        rx.el.ul(
            *[rx.el.li(name, class_name="chip") for name in NEIGHBORHOODS],
            class_name="chips",
        ),
        id="area",
        class_name="section-card",
        aria_labelledby="area-title",
    )


def gallery() -> rx.Component:
    return rx.el.section(
        _heading(
            "Gallery",
            "Previous work",
            "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
            "gallery-title",
        ),
        rx.el.div(
            rx.el.div(
                _track(),
                rx.el.button(
                    type="button",
                    class_name="gal-open",
                    id="gallery-stage",
                    aria_label="Open larger photo",
                    on_click=_fire(open_lightbox),
                ),
                class_name="gal-viewport",
            ),
            rx.el.button(
                _chevron(True),
                type="button",
                id="gallery-prev",
                class_name="gal-arrow gal-prev",
                aria_label="Previous photo",
                on_click=_fire(gallery_prev),
            ),
            rx.el.button(
                _chevron(False),
                type="button",
                id="gallery-next",
                class_name="gal-arrow gal-next",
                aria_label="Next photo",
                on_click=_fire(gallery_next),
            ),
            class_name="gal-frame",
        ),
        _gallery_meta(),
        rx.el.div(
            *[
                rx.el.button(
                    rx.el.img(src=_photo(photo), alt="", class_name="gal-thumb-img"),
                    type="button",
                    class_name=rx.cond(
                        _gindex() == index,
                        "gal-thumb is-on",
                        "gal-thumb",
                    ),
                    aria_label=photo["caption"],
                    aria_pressed=_gindex() == index,
                    on_click=show_photo(index),
                )
                for index, photo in enumerate(GALLERY)
            ],
            class_name="gal-thumbs",
            role="tablist",
            aria_label="Choose a photo",
        ),
        id="gallery",
        class_name="section-card",
        aria_labelledby="gallery-title",
    )


def about() -> rx.Component:
    return rx.el.section(
        _heading(
            "Why us",
            "Why crews hire a lead like this",
            title_id="about-title",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="inset-card reason-card",
                )
                for item in REASONS
            ],
            class_name="reason-grid",
        ),
        rx.el.p(
            "Put your Washington contractor registration and insurance carrier here.",
            class_name="fine",
        ),
        id="about",
        class_name="section-card about",
        aria_labelledby="about-title",
    )


def _footer_link(label: str, href: str) -> rx.Component:
    return rx.el.a(label, href=href, on_click=_jump(href))


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.p(BUSINESS["name"], class_name="footer-name"),
                rx.el.span(class_name="inlay", aria_hidden="true"),
                rx.el.p(
                    "General contracting for Seattle houses and small commercial jobs.",
                    class_name="footer-blurb",
                ),
                rx.el.p(BUSINESS["region"], class_name="footer-region"),
            ),
            rx.el.div(
                rx.el.p("Contact", class_name="footer-label"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="contact-phone",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="contact-email",
                ),
                rx.el.p(
                    f"{BUSINESS['street']}",
                    rx.el.br(),
                    BUSINESS["city_line"],
                    class_name="contact-address",
                ),
                rx.el.p(BUSINESS["hours"], class_name="contact-hours"),
            ),
            rx.el.nav(
                rx.el.p("On this page", class_name="footer-label"),
                _footer_link("Services", "#services"),
                _footer_link("Work", "#work"),
                _footer_link("Reviews", "#reviews"),
                _footer_link("Service area", "#area"),
                _footer_link("Previous work", "#gallery"),
                _footer_link("Why us", "#about"),
                _footer_link("Request a quote", "#quote"),
                aria_label="Footer",
            ),
            class_name="footer-grid",
        ),
        rx.el.p(FOOTER_NOTE, class_name="footer-note"),
        class_name="site-footer",
    )


def index() -> rx.Component:
    open_flag = _flag(menu_open)
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            *CLIENT_VARS,
            bind_keys(),
            rx.cond(
                open_flag,
                rx.el.button(
                    type="button",
                    class_name="dock-backdrop",
                    aria_label="Close menu",
                    on_click=_fire(close_menu),
                ),
            ),
            dock(),
            rx.el.main(
                hero(),
                rx.el.div(
                    services(),
                    work(),
                    reviews(),
                    area(),
                    gallery(),
                    about(),
                    class_name="stack",
                ),
                id="main",
                tab_index=-1,
            ),
            footer(),
            _lightbox(),
            class_name="page",
        ),
        class_name="shell",
    )


def _gindex():
    return gallery_index if not STATIC else gallery_index.value


def _track() -> rx.Component:
    return rx.el.div(
        *[
            rx.el.img(
                src=_photo(photo),
                alt=photo["alt"],
                class_name="gal-slide",
                draggable=False,
            )
            for photo in GALLERY
        ],
        class_name="gal-track",
        style={"--slide": _gindex()},
    )


def _gallery_meta() -> rx.Component:
    label = caption if not STATIC else caption()
    count = count_label if not STATIC else count_label()
    return rx.el.div(
        rx.el.p(label, class_name="gal-caption"),
        rx.el.p(count, class_name="gal-count"),
        class_name="gal-meta",
    )


def _lightbox() -> rx.Component:
    return rx.cond(
        _flag(lightbox_open),
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                on_click=_fire(close_lightbox),
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=_fire(gallery_prev),
                ),
                rx.el.figure(
                    rx.el.div(
                        _track(),
                        class_name="lb-viewport",
                        id="lightbox-stage",
                    ),
                    rx.el.figcaption(
                        rx.el.span(caption if not STATIC else caption()),
                        rx.el.span(
                            count_label if not STATIC else count_label(),
                            class_name="gal-count",
                        ),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=_fire(gallery_next),
                ),
                rx.el.button(
                    "×",
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=_fire(close_lightbox),
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )
