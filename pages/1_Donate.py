"""Page 1: Donate a Medicine — NGLORA 'Apothecary's Formulary' Style."""

from __future__ import annotations

import uuid

import streamlit as st
import streamlit.components.v1 as components

from utils.auth import get_current_user, is_admin, open_login_popup, require_role
from utils.db import (
    UPLOADS_DIR,
    create_admin_request,
    create_medicine,
    get_latest_admin_request,
    init_db,
)
from utils.style import (
    ICON_CAMERA_SVG,
    ICON_CHECK_SVG,
    apply_v2_theme,
    render_disclaimer,
    render_topbar,
)

st.set_page_config(
    page_title="Donate a medicine | Medicine Waste Reduction",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as User")

_ACCEPT_CHECK_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#346EAA" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

_REJECT_X_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#5B6770" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>'
)


def _render_admin_request_section(quiet: bool = False) -> None:
    """Render the 'Want to become an Admin' trigger and request form at the bottom of Donate."""
    if quiet:
        st.markdown(
            """<style>
.st-key-admin_req_quiet_link {
  margin-top: 16px !important;
}
.st-key-admin_req_quiet_link button,
.st-key-admin_req_quiet_link button[data-testid="stBaseButton-tertiary"],
.st-key-admin_req_quiet_link button[data-testid="stBaseButton-secondary"],
.st-key-admin_req_quiet_link button:hover,
.st-key-admin_req_quiet_link button:focus {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  min-height: auto !important;
  height: auto !important;
  width: auto !important;
  color: #346EAA !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  box-shadow: none !important;
}
.st-key-admin_req_quiet_link button * {
  color: #346EAA !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  margin: 0 !important;
  padding: 0 !important;
}
.st-key-admin_req_quiet_link button:hover * {
  text-decoration: underline !important;
  color: #000000 !important;
}
</style>""",
            unsafe_allow_html=True,
        )
        clicked_admin_box = st.button("Want to become an Admin?", key="admin_req_quiet_link", type="tertiary")
    else:
        st.markdown(
            """<style>
.admin-req-divider {
  margin: 32px 0 20px;
  border-top: 1px solid rgba(0, 0, 0, 0.12);
}
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) {
  display: flex !important;
  align-items: center !important;
  justify-content: flex-start !important;
  gap: 8px !important;
}
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) > div[data-testid="stColumn"] {
  flex: 0 0 auto !important;
  width: auto !important;
  min-width: auto !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  align-self: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) [data-testid="stVerticalBlock"],
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) [data-testid="stElementContainer"],
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) [data-testid="stMarkdown"],
div[data-testid="stHorizontalBlock"]:has(.admin-req-heading-text) [data-testid="stMarkdownContainer"] {
  margin: 0 !important;
  padding: 0 !important;
  gap: 0 !important;
  display: flex !important;
  align-items: center !important;
}
.admin-req-heading-text {
  display: inline-flex;
  align-items: center;
  height: 34px;
  font-size: 20px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  white-space: nowrap;
  line-height: 1;
}
.st-key-admin_req_trigger button,
.st-key-admin_req_trigger button[data-testid="stBaseButton-primary"],
.st-key-admin_req_trigger button[data-testid="baseButton-primary"],
.st-key-admin_req_trigger .stButton > button[kind="primary"] {
  background: #346EAA !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 10px !important;
  min-height: 34px !important;
  height: 34px !important;
  width: auto !important;
  min-width: max-content !important;
  padding: 0 14px !important;
  font-size: 18px !important;
  font-weight: 600 !important;
  line-height: 1 !important;
  white-space: nowrap !important;
}
.st-key-admin_req_trigger button * {
  color: #FFFFFF !important;
  font-size: 18px !important;
  font-weight: 600 !important;
  line-height: 1 !important;
  margin: 0 !important;
  padding: 0 !important;
  white-space: nowrap !important;
}
.st-key-admin_req_trigger button:hover {
  background: #000000 !important;
}
.st-key-admin_req_card {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 24px !important;
  margin-top: 12px !important;
}
</style>
<div class="admin-req-divider"></div>""",
            unsafe_allow_html=True,
        )

        h_text, h_btn = st.columns([2.2, 0.8], gap="small", vertical_alignment="center")
        with h_text:
            st.markdown('<span class="admin-req-heading-text">Want to become an</span>', unsafe_allow_html=True)
        with h_btn:
            clicked_admin_box = st.button("Admin", key="admin_req_trigger", type="primary")

    current_user = get_current_user()
    if clicked_admin_box:
        if current_user is None:
            open_login_popup()
        else:
            st.session_state["show_admin_request_form"] = not st.session_state.get("show_admin_request_form", False)

    if current_user is not None:
        latest_req = get_latest_admin_request(current_user["id"])
        if latest_req is not None:
            st.markdown(
                f'<p style="margin:8px 0 0; font-size:14px; color:#4A5560;">'
                f'Admin request status: <strong style="color:#000000;">{latest_req["status"]}</strong></p>',
                unsafe_allow_html=True,
            )

        if st.session_state.get("show_admin_request_form", False):
            with st.container(key="admin_req_card"):
                if is_admin(current_user):
                    st.info("You already have admin access.")
                elif latest_req is not None and latest_req["status"] == "Pending":
                    st.info("Status: Pending. You already have a pending admin request.")
                else:
                    with st.form("admin_request_form", clear_on_submit=True):
                        applicant_name = st.text_input(
                            "Full name or organization name",
                            value=current_user["name"],
                            placeholder="e.g., Jordan Lee or Community Care Clinic",
                        )
                        applicant_type = st.selectbox("Applicant type", ["Individual", "Organization"])
                        contact_email = st.text_input(
                            "Contact email",
                            value=current_user["email"],
                            placeholder="you@example.com",
                        )
                        reason = st.text_area(
                            "Reason for applying",
                            placeholder="Share your background and why you want to review donated medicine packs.",
                        )
                        if st.form_submit_button("Submit admin request", type="primary", use_container_width=True):
                            fresh_user = get_current_user()
                            if fresh_user is None:
                                open_login_popup()
                            else:
                                try:
                                    create_admin_request(
                                        user_id=fresh_user["id"],
                                        applicant_name=applicant_name,
                                        applicant_type=applicant_type,
                                        contact_email=contact_email,
                                        reason=reason,
                                    )
                                    st.success("Admin request submitted. Status: Pending.")
                                    st.rerun()
                                except ValueError as exc:
                                    st.error(str(exc))


def _attach_steps_scroll_resistance() -> None:
    """Apply smooth wheel-only scroll resistance while 'How donating works' is near viewport center."""
    components.html(
        """
        <script>
        (function () {
          // Adjustable resistance settings:
          const RESISTANCE_STRENGTH = 0.6; // 0 = normal speed, 0.6 = 40% speed at center
          const RESISTANCE_DISTANCE = 200; // px from viewport vertical center

          let parentWin, parentDoc;
          try {
            parentWin = window.parent;
            parentDoc = parentWin.document;
          } catch (e) {
            return;
          }

          if (typeof parentWin.__donateScrollResistanceCleanup === "function") {
            parentWin.__donateScrollResistanceCleanup();
            parentWin.__donateScrollResistanceCleanup = null;
          }

          if (
            parentWin.matchMedia &&
            parentWin.matchMedia("(prefers-reduced-motion: reduce)").matches
          ) {
            return;
          }

          function findStepsSection() {
            const steps = parentDoc.querySelector(".donate-out-steps") || parentDoc.querySelector(".gate-steps");
            return steps ? steps.closest(".gate-panel") || steps : null;
          }

          function findScrollContainer() {
            const candidates = [
              parentDoc.querySelector('[data-testid="stMain"]'),
              parentDoc.querySelector('[data-testid="stAppViewContainer"]'),
              parentDoc.scrollingElement,
              parentDoc.documentElement,
              parentDoc.body,
            ];
            for (const el of candidates) {
              if (!el) continue;
              const cs = parentWin.getComputedStyle(el);
              const overflowY = cs.overflowY;
              const scrollable =
                el.scrollHeight > el.clientHeight + 2 &&
                (overflowY === "auto" ||
                  overflowY === "scroll" ||
                  el === parentDoc.scrollingElement ||
                  el === parentDoc.documentElement);
              if (scrollable) return el;
            }
            return parentDoc.scrollingElement || parentDoc.documentElement;
          }

          let active = true;

          function cleanup() {
            if (!active) return;
            active = false;
            parentWin.removeEventListener("wheel", onWheel, { capture: true });
            parentWin.__donateScrollResistanceCleanup = null;
            parentWin.__donateScrollResistanceActive = false;
          }

          function onWheel(e) {
            if (!active || e.ctrlKey) return;

            const section = findStepsSection();
            if (!section || !parentDoc.contains(section)) {
              cleanup();
              return;
            }

            if (Math.abs(e.deltaY) < 0.01) return;

            const scroller = findScrollContainer();
            if (!scroller) return;

            const isRoot =
              scroller === parentDoc.scrollingElement ||
              scroller === parentDoc.documentElement ||
              scroller === parentDoc.body;

            const scrollerRect = isRoot
              ? { top: 0, height: parentWin.innerHeight }
              : scroller.getBoundingClientRect();

            const viewportCenter = scrollerRect.top + scrollerRect.height / 2;
            const secRect = section.getBoundingClientRect();
            const secCenter = secRect.top + secRect.height / 2;
            const dist = Math.abs(secCenter - viewportCenter);

            if (dist >= RESISTANCE_DISTANCE) {
              return; // Outside resistance zone: scroll completely normally
            }

            // Convert deltaY to pixels across mouse wheel (lines/pages) and trackpad (pixels)
            let deltaPx = e.deltaY;
            if (e.deltaMode === 1) {
              deltaPx *= 16;
            } else if (e.deltaMode === 2) {
              deltaPx *= scrollerRect.height;
            }

            // Never trap user at scroll boundaries
            const maxScroll = scroller.scrollHeight - scroller.clientHeight;
            const curScroll = isRoot ? parentWin.scrollY : scroller.scrollTop;
            if ((deltaPx < 0 && curScroll <= 0) || (deltaPx > 0 && curScroll >= maxScroll - 1)) {
              return;
            }

            // Smoothstep easing: 1.0 at edge of zone -> (1 - RESISTANCE_STRENGTH) at center
            const u = 1 - dist / RESISTANCE_DISTANCE;
            const ease = u * u * (3 - 2 * u);
            const speed = 1 - RESISTANCE_STRENGTH * ease;

            e.preventDefault();
            if (isRoot) {
              parentWin.scrollBy({ top: deltaPx * speed, left: e.deltaX, behavior: "auto" });
            } else {
              scroller.scrollTop += deltaPx * speed;
              if (e.deltaX) scroller.scrollLeft += e.deltaX;
            }
          }

          parentWin.addEventListener("wheel", onWheel, { passive: false, capture: true });
          parentWin.__donateScrollResistanceCleanup = cleanup;
          parentWin.__donateScrollResistanceActive = true;
          window.addEventListener("unload", cleanup);
          window.addEventListener("pagehide", cleanup);
        })();
        </script>
        """,
        height=0,
        scrolling=False,
    )


if get_current_user() is None:
    st.markdown(
        """<style>
.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 1000px !important;
  padding-top: 0 !important;
  padding-bottom: 56px !important;
  padding-left: 40px !important;
  padding-right: 40px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}
div[data-testid="stHorizontalBlock"]:has(.donate-out-title) {
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  gap: 32px !important;
  margin-top: 48px !important;
  margin-bottom: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.donate-out-title) > div[data-testid="stColumn"]:last-child {
  display: flex !important;
  flex-direction: column !important;
  align-items: flex-end !important;
  justify-content: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.donate-out-title) > div[data-testid="stColumn"]:last-child [data-testid="stVerticalBlock"] {
  gap: 8px !important;
  align-items: center !important;
  width: fit-content !important;
}
.donate-out-title {
  width: fit-content;
  font-size: 42px !important;
  font-weight: 800 !important;
  line-height: 1.15 !important;
  letter-spacing: -0.025em !important;
  background: linear-gradient(110deg,
    #000 43%, #444 47%, #fff 50%, #444 53%, #000 57%)
    100% 0 / 250% 100% no-repeat;
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent !important;
  -webkit-text-fill-color: transparent !important;
  margin: 0 0 8px !important;
  animation: donate-wipe 1.8s cubic-bezier(.45, 0, .25, 1) 0.4s forwards,
             donate-glow 2.4s ease-in-out 1.3s;
}
@keyframes donate-wipe { to { background-position: 0 0; } }
@keyframes donate-glow {
  0%, 100% { filter: drop-shadow(0 0 0 transparent); }
  40% { filter: drop-shadow(0 0 8px rgba(150, 181, 216, 0.7)); }
}
.donate-out-subtitle {
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
  max-width: 580px;
}
.st-key-donate_out_login_btn button,
.st-key-donate_out_login_btn button[data-testid="stBaseButton-primary"],
.st-key-donate_out_login_btn button[data-testid="baseButton-primary"],
.st-key-donate_out_login_btn .stButton > button[kind="primary"] {
  background: #346EAA !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 8px !important;
  height: 44px !important;
  min-height: 44px !important;
  width: auto !important;
  min-width: 176px !important;
  padding: 0 24px !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  white-space: nowrap !important;
  box-shadow: none !important;
}
.st-key-donate_out_login_btn button:hover {
  background: #000000 !important;
}
.st-key-donate_out_signup_link button,
.st-key-donate_out_signup_link button[data-testid="stBaseButton-tertiary"],
.st-key-donate_out_signup_link button[data-testid="stBaseButton-secondary"],
.st-key-donate_out_signup_link button:hover,
.st-key-donate_out_signup_link button:focus {
  background: transparent !important;
  border: none !important;
  padding: 4px 0 !important;
  min-height: auto !important;
  height: auto !important;
  width: auto !important;
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  box-shadow: none !important;
}
.st-key-donate_out_signup_link button * {
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  margin: 0 !important;
  padding: 0 !important;
}
.st-key-donate_out_signup_link button:hover * {
  text-decoration: underline !important;
}
.donate-out-section {
  margin-top: 64px;
}
.donate-out-heading {
  font-size: 18px !important;
  font-weight: 600 !important;
  line-height: 1.35 !important;
  color: #000000 !important;
  margin: 0 0 24px !important;
}
.donate-out-steps {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0;
}
.donate-out-step {
  padding: 0 24px;
  border-right: 1px solid #D5D7DD;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.donate-out-step:first-child {
  padding-left: 0;
}
.donate-out-step:last-child {
  padding-right: 0;
  border-right: none;
}
.donate-out-step-num {
  width: 28px;
  height: 28px;
  border-radius: 999px;
  background: #346EAA;
  color: #FFFFFF !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-variant-numeric: tabular-nums;
}
.donate-out-step-title {
  font-size: 16px !important;
  font-weight: 600 !important;
  line-height: 1.35 !important;
  color: #000000 !important;
  margin: 0 !important;
}
.donate-out-step-desc {
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}
.donate-out-rules {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0;
}
.donate-out-rule-col {
  padding: 0 32px;
  border-right: 1px solid #D5D7DD;
}
.donate-out-rule-col:first-child {
  padding-left: 0;
}
.donate-out-rule-col:last-child {
  padding-right: 0;
  border-right: none;
}
.donate-out-rule-head {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px !important;
  font-weight: 600 !important;
  line-height: 1.35 !important;
  color: #000000 !important;
  margin: 0 0 8px !important;
}
.donate-out-rule-desc {
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}
.donate-out-footer {
  margin-top: 64px;
  padding-top: 32px;
  border-top: 1px solid #D5D7DD;
  font-size: 13px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: #5B6770 !important;
}
@media (max-width: 768px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.donate-out-title) {
    margin-top: 32px !important;
    gap: 16px !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.donate-out-title) > div[data-testid="stColumn"]:last-child {
    align-items: flex-start !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.donate-out-title) > div[data-testid="stColumn"]:last-child [data-testid="stVerticalBlock"] {
    align-items: flex-start !important;
  }
  .donate-out-steps,
  .donate-out-rules {
    grid-template-columns: 1fr;
  }
  .donate-out-step,
  .donate-out-rule-col {
    padding: 20px 0 !important;
    border-right: none;
    border-bottom: 1px solid #D5D7DD;
  }
  .donate-out-step:first-child,
  .donate-out-rule-col:first-child {
    padding-top: 0 !important;
  }
  .donate-out-step:last-child,
  .donate-out-rule-col:last-child {
    padding-bottom: 0 !important;
    border-bottom: none;
  }
}
</style>""",
        unsafe_allow_html=True,
    )

    h_left, h_right = st.columns([2.2, 1.0], gap="medium", vertical_alignment="center")
    with h_left:
        st.markdown(
            '<div class="donate-out-title" role="heading" aria-level="1">Donate a medicine</div>'
            '<p class="donate-out-subtitle">'
            'Give sealed, in-date medicine a second use. An admin checks every pack before it is listed.'
            '</p>',
            unsafe_allow_html=True,
        )
    with h_right:
        if st.button("Log in to donate", key="donate_out_login_btn", type="primary"):
            st.session_state["login_mode"] = "user"
            st.session_state["show_signup"] = False
            st.switch_page("pages/0_Login.py")
        if st.button("Create an account", key="donate_out_signup_link", type="tertiary"):
            st.session_state["login_mode"] = "user"
            st.session_state["show_signup"] = True
            st.switch_page("pages/0_Login.py")

    st.markdown(
        '<div class="donate-out-section">'
        '<div class="donate-out-heading">How it works</div>'
        '<div class="donate-out-steps">'
        '<div class="donate-out-step">'
        '<span class="donate-out-step-num">1</span>'
        '<div class="donate-out-step-title">Check your pack</div>'
        '<p class="donate-out-step-desc">Sealed, unopened, in original packaging.</p>'
        '</div>'
        '<div class="donate-out-step">'
        '<span class="donate-out-step-num">2</span>'
        '<div class="donate-out-step-title">Add details and photos</div>'
        '<p class="donate-out-step-desc">Name, strength, quantity, expiry date, city, and front and back photos.</p>'
        '</div>'
        '<div class="donate-out-step">'
        '<span class="donate-out-step-num">3</span>'
        '<div class="donate-out-step-title">Admin review</div>'
        '<p class="donate-out-step-desc">Approved packs appear for buyers. Track the status in My Orders.</p>'
        '</div>'
        '</div>'
        '</div>'
        '<div class="donate-out-section">'
        '<div class="donate-out-heading">Before you donate</div>'
        '<div class="donate-out-rules">'
        '<div class="donate-out-rule-col">'
        f'<div class="donate-out-rule-head">{_ACCEPT_CHECK_SVG}<span>We accept</span></div>'
        '<p class="donate-out-rule-desc">Unopened, factory-sealed, in-date medicine in original packaging.</p>'
        '</div>'
        '<div class="donate-out-rule-col">'
        f'<div class="donate-out-rule-head">{_REJECT_X_SVG}<span>We can\'t accept</span></div>'
        '<p class="donate-out-rule-desc">Opened, damaged or expired packs, and controlled or refrigerated medicines.</p>'
        '</div>'
        '</div>'
        '</div>'
        '<div class="donate-out-footer">'
        'Medicine Waste Reduction does not provide medical advice or guarantee that a medicine '
        'suits any person. Every pack is reviewed by an admin before listing and again at pickup.'
        '</div>',
        unsafe_allow_html=True,
    )

    _render_admin_request_section(quiet=True)
    _attach_steps_scroll_resistance()
    st.stop()

user = require_role(("user", "driver"), "Donate a medicine")


def _render_photo_slot(slot_id: str, title: str, helper: str) -> dict | None:
    """Render a flat 0px-radius dashed upload slot with preview + Replace."""
    rev_key = f"{slot_id}_rev"
    if rev_key not in st.session_state:
        st.session_state[rev_key] = 0
    uploader_key = f"{slot_id}_file_{st.session_state[rev_key]}"
    cache_key = f"{slot_id}_cached"

    st.markdown(
        f'<div class="upload-slot-header">'
        f'<span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
        f'<div><div class="upload-slot-title">{title}<span class="upload-slot-req">*</span></div>'
        f'<div class="upload-slot-helper">{helper} · PNG, JPG, WEBP</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    cached = st.session_state.get(cache_key)
    if cached is not None:
        st.markdown(
            f'<div class="upload-preview-badge">{ICON_CHECK_SVG}<span>Photo attached</span></div>',
            unsafe_allow_html=True,
        )
        p_col, b_col = st.columns([1.4, 0.8], gap="small")
        with p_col:
            st.image(cached["bytes"], width=150)
        with b_col:
            st.caption(cached["name"])
            if st.button("Replace", key=f"{slot_id}_replace_{st.session_state[rev_key]}", type="secondary", use_container_width=True):
                st.session_state.pop(cache_key, None)
                st.session_state[rev_key] += 1
                st.rerun()
        return cached

    uploaded = st.file_uploader(
        title,
        type=["png", "jpg", "jpeg", "webp"],
        key=uploader_key,
        label_visibility="collapsed",
    )
    if uploaded is not None:
        st.session_state[cache_key] = {"name": uploaded.name, "bytes": uploaded.getvalue()}
        st.rerun()
    return None


# Center-aligned headline & subtitle with shine animation and steady #EAF1F8 background
st.markdown(
    """<style>
.stApp,
html,
body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
header[data-testid="stHeader"] {
    background: #EAF1F8 !important;
}
.shine-title {
    width: fit-content;
    font-size: 42px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.025em;
    background: linear-gradient(110deg,
        #000 43%, #444 47%, #fff 50%, #444 53%, #000 57%)
        100% 0 / 250% 100% no-repeat;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent !important;
    -webkit-text-fill-color: transparent !important;
    margin: 0 auto 14px;
    animation: wipe 1.8s cubic-bezier(.45, 0, .25, 1) 0.4s forwards,
               glow 2.4s ease-in-out 1.3s;
}
@keyframes wipe { to { background-position: 0 0; } }
@keyframes glow {
    0%, 100% { filter: drop-shadow(0 0 0 transparent); }
    40% { filter: drop-shadow(0 0 8px rgba(150, 181, 216, 0.7)); }
}
</style>
<div class="formulary-hero" style="max-width:780px;">
<div class="shine-title" role="heading" aria-level="1">Donate a medicine</div>
<p class="formulary-subtitle">
Enter the pack details and upload front and back photos. An admin reviews every submission before listing it.
</p>
<span class="formulary-tag">Status: Pending review</span>
</div>""",
    unsafe_allow_html=True,
)

# Symmetrical two equal columns on desktop, stacked on mobile
left_col, right_col = st.columns(2, gap="large")

with left_col:
    with st.container(border=True, key="donate_form_card"):
        st.markdown(
            '<h3 style="margin:0 0 16px;">Medicine details</h3>',
            unsafe_allow_html=True,
        )

        r1a, r1b = st.columns(2, gap="medium")
        with r1a:
            medicine_name = st.text_input("Medicine name", placeholder="e.g., Amoxicillin", key="page_don_name")
        with r1b:
            strength = st.text_input("Strength", placeholder="e.g., 500 mg", key="page_don_strength")

        r2a, r2b = st.columns(2, gap="medium")
        with r2a:
            quantity = st.number_input("Quantity", min_value=1, max_value=100, value=1, step=1, key="page_don_qty")
        with r2b:
            expiry_date = st.text_input("Expiry date", placeholder="MM / YYYY", key="page_don_exp")

        city_area = st.text_input("City or area", placeholder="e.g., Austin", key="page_don_city")

        st.markdown(
            '<h3 style="margin:20px 0 8px;">Your contact information</h3>'
            '<p style="margin:0 0 12px; font-size:13px; color:#5B6770;">'
            'Shown to signed-in buyers who want to contact you about this pack.</p>',
            unsafe_allow_html=True,
        )
        c_name_col, c_phone_col = st.columns(2, gap="medium")
        with c_name_col:
            contact_name = st.text_input(
                "Contact name",
                value=user["name"],
                placeholder="Your name",
                key="page_don_contact_name",
            )
        with c_phone_col:
            contact_phone = st.text_input(
                "Phone number (optional)",
                placeholder="e.g., (555) 123-4567",
                key="page_don_contact_phone",
            )
        contact_email = st.text_input(
            "Contact email",
            value=user["email"],
            placeholder="you@example.com",
            key="page_don_contact_email",
        )

        # Square numbered progress steps with thin 1px connecting lines
        st.markdown(
            '<div class="step-flow">'
            '<div class="step-flow-item step-current"><span class="step-sq">1</span><span>Submit</span></div>'
            '<div class="step-sep"></div>'
            '<div class="step-flow-item"><span class="step-sq">2</span><span>Admin review</span></div>'
            '<div class="step-sep"></div>'
            '<div class="step-flow-item"><span class="step-sq">3</span><span>Listing goes live</span></div>'
            '</div>',
            unsafe_allow_html=True,
        )

        submit_clicked = st.button(
            "Send for review",
            type="primary",
            use_container_width=True,
            key="page_don_submit",
        )

        st.markdown(
            '<div class="trust-microcopy">'
            'Only unopened, factory-sealed, in-date medicines are accepted.'
            '</div>',
            unsafe_allow_html=True,
        )

with right_col:
    with st.container(border=True, key="donate_photos_card"):
        st.markdown(
            '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">'
            '<h3 style="margin:0;">Pack photos</h3>'
            '<span class="formulary-tag">Both required</span>'
            '</div>',
            unsafe_allow_html=True,
        )

        front_photo = _render_photo_slot(
            slot_id="page_don_front",
            title="Front of the pack",
            helper="Show the medicine name and sealed packaging",
        )
        st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)
        back_photo = _render_photo_slot(
            slot_id="page_don_back",
            title="Back of the pack",
            helper="Show the expiry date and batch number",
        )

        st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)
        if "page_don_extra_rev" not in st.session_state:
            st.session_state["page_don_extra_rev"] = 0
        if "page_don_show_extra" not in st.session_state:
            st.session_state["page_don_show_extra"] = False

        extra_cached: list[dict] = st.session_state.get("page_don_extra_cached", [])
        btn_label = (
            f"Hide extra photos ({len(extra_cached)} attached)"
            if st.session_state["page_don_show_extra"]
            else (f"Add extra photos ({len(extra_cached)} attached)" if extra_cached else "Add extra photos")
        )
        if st.button(btn_label, key="page_don_toggle_extra", type="secondary", use_container_width=True):
            st.session_state["page_don_show_extra"] = not st.session_state["page_don_show_extra"]
            st.rerun()

        if st.session_state["page_don_show_extra"]:
            st.markdown(
                f'<div class="upload-slot-header" style="margin-top:12px;">'
                f'<span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
                f'<div><div class="upload-slot-title">Extra photos</div>'
                f'<div class="upload-slot-helper">Side seal, batch label, or close-ups · PNG, JPG, WEBP</div></div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            extra_uploads = st.file_uploader(
                "Extra photos",
                type=["png", "jpg", "jpeg", "webp"],
                accept_multiple_files=True,
                key=f"page_don_extra_files_{st.session_state['page_don_extra_rev']}",
                label_visibility="collapsed",
            )
            if extra_uploads:
                st.session_state["page_don_extra_cached"] = [
                    {"name": f.name, "bytes": f.getvalue()} for f in extra_uploads
                ]
                extra_cached = st.session_state["page_don_extra_cached"]

            if extra_cached:
                st.markdown(
                    f'<div class="upload-preview-badge">{ICON_CHECK_SVG}'
                    f'<span>{len(extra_cached)} extra photo(s) attached</span></div>',
                    unsafe_allow_html=True,
                )
                prev_cols = st.columns(min(len(extra_cached), 3), gap="small")
                for i, item in enumerate(extra_cached):
                    with prev_cols[i % len(prev_cols)]:
                        st.image(item["bytes"], caption=item["name"], use_container_width=True)
                if st.button("Clear extra photos", key="page_don_clear_extra", type="secondary"):
                    st.session_state.pop("page_don_extra_cached", None)
                    st.session_state["page_don_extra_rev"] += 1
                    st.rerun()

if submit_clicked:
    errors = []
    if not medicine_name.strip():
        errors.append("Enter the medicine name.")
    if not strength.strip():
        errors.append("Enter the strength (for example, 500 mg).")
    if not expiry_date.strip():
        errors.append("Enter the expiry date (for example, 08 / 2028).")
    if not city_area.strip():
        errors.append("Enter your city or area.")
    if not contact_name.strip():
        errors.append("Enter your contact name.")
    if not contact_email.strip():
        errors.append("Enter your contact email.")
    if front_photo is None:
        errors.append("Upload a front photo of the pack.")
    if back_photo is None:
        errors.append("Upload a back photo showing the expiry date and batch number.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
        f_ext = front_photo["name"].split(".")[-1].lower()
        b_ext = back_photo["name"].split(".")[-1].lower()
        f_path = UPLOADS_DIR / f"don_front_{uuid.uuid4().hex[:10]}.{f_ext}"
        b_path = UPLOADS_DIR / f"don_back_{uuid.uuid4().hex[:10]}.{b_ext}"
        f_path.write_bytes(front_photo["bytes"])
        b_path.write_bytes(back_photo["bytes"])

        extra_paths: list[str] = []
        for ex in st.session_state.get("page_don_extra_cached", []):
            ex_ext = ex["name"].split(".")[-1].lower()
            ex_path = UPLOADS_DIR / f"don_extra_{uuid.uuid4().hex[:10]}.{ex_ext}"
            ex_path.write_bytes(ex["bytes"])
            extra_paths.append(str(ex_path))

        med_id = create_medicine(
            donor_id=user["id"],
            medicine_name=medicine_name,
            strength=strength,
            quantity=int(quantity),
            expiry_date=expiry_date,
            city_area=city_area,
            front_photo=str(f_path),
            back_photo=str(b_path),
            extra_photos=extra_paths or None,
            contact_name=contact_name,
            contact_email=contact_email,
            contact_phone=contact_phone,
        )
        for slot in ("page_don_front", "page_don_back"):
            st.session_state.pop(f"{slot}_cached", None)
            st.session_state[f"{slot}_rev"] = st.session_state.get(f"{slot}_rev", 0) + 1
        st.session_state.pop("page_don_extra_cached", None)
        st.session_state["page_don_extra_rev"] = st.session_state.get("page_don_extra_rev", 0) + 1
        st.session_state["page_don_show_extra"] = False
        st.success(
            f"Submitted #{med_id}: {medicine_name} {strength} is now Pending review. "
            "Track its status in My Orders."
        )

_render_admin_request_section()
render_disclaimer()
