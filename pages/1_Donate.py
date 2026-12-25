"""Page 1: Donate a Medicine — NGLORA 'Apothecary's Formulary' Style."""

from __future__ import annotations

import uuid

import streamlit as st
import streamlit.components.v1 as components

from utils.auth import get_current_user, is_admin, open_login_popup, render_signed_out_gate, require_role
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
    page_title="Donate a Medicine | Medicine Waste Reduction",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as User")

def _render_admin_request_section() -> None:
    """Render the 'Want to become an [Admin]' trigger and request form at the bottom of Donate."""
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
                    st.info("Status: Pending — You already have a pending admin request.")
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
            const steps = parentDoc.querySelector(".gate-steps");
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
    render_signed_out_gate(
        page_title="Donate a medicine",
        subtitle="Give sealed, in-date medicine a second use. An admin checks every pack before it is listed.",
        steps_heading="How donating works",
        steps=[
            ("Check your pack", "It must be sealed, unopened and in its original packaging."),
            ("Add the details and two photos", "Name, strength, quantity, expiry date, city, and a front and back photo."),
            ("An admin reviews it", "Approved packs appear for buyers. You see the status in My Orders."),
        ],
        cta_heading="Sign in to donate",
        cta_body="You need an account to submit a donation and follow its status.",
        cta_note="Takes about two minutes.",
        checklist_heading="What you'll need",
        checklist_items=[
            "A sealed, unopened medicine in original packaging",
            "A visible expiry date and batch number on the back",
            "A clear front photo and back photo",
        ],
        accept_text="Unopened, factory-sealed, in-date medicine in original packaging",
        reject_text="Opened, damaged or expired packs, and controlled or refrigerated medicines",
        show_disclaimer=False,
        stop=False,
        key_prefix="donate",
        shine_title=True,
    )
    _render_admin_request_section()
    _attach_steps_scroll_resistance()
    st.markdown(
        '<div class="gate-disclaimer">'
        'Medicine Waste Reduction does not provide medical advice or guarantee that a medicine '
        'suits any person. Every pack is reviewed by an admin before listing and again at pickup.'
        '</div>',
        unsafe_allow_html=True,
    )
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
Thank you for helping medicine reach someone who needs it. Add the details and two photos, and an admin will check them.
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
            else (f"+ Add extra photos ({len(extra_cached)} attached)" if extra_cached else "+ Add extra photos")
        )
        if st.button(btn_label, key="page_don_toggle_extra", type="secondary", use_container_width=True):
            st.session_state["page_don_show_extra"] = not st.session_state["page_don_show_extra"]
            st.rerun()

        if st.session_state["page_don_show_extra"]:
            st.markdown(
                f'<div class="upload-slot-header" style="margin-top:12px;">'
                f'<span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
                f'<div><div class="upload-slot-title">Extra photos (optional)</div>'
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
        errors.append("Please enter the medicine name.")
    if not strength.strip():
        errors.append("Please enter the strength (e.g., 500 mg).")
    if not expiry_date.strip():
        errors.append("Please enter the expiry date (e.g., 08 / 2028).")
    if not city_area.strip():
        errors.append("Please enter your city or area.")
    if front_photo is None:
        errors.append("Front of the pack photo is required.")
    if back_photo is None:
        errors.append("Back of the pack photo (expiry date and batch number) is required.")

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
        )
        for slot in ("page_don_front", "page_don_back"):
            st.session_state.pop(f"{slot}_cached", None)
            st.session_state[f"{slot}_rev"] = st.session_state.get(f"{slot}_rev", 0) + 1
        st.session_state.pop("page_don_extra_cached", None)
        st.session_state["page_don_extra_rev"] = st.session_state.get("page_don_extra_rev", 0) + 1
        st.session_state["page_don_show_extra"] = False
        st.success(
            f"Submitted #{med_id}: **{medicine_name} {strength}** is now **Pending review**. "
            "Track its approval status in My Orders."
        )

_render_admin_request_section()
render_disclaimer()
