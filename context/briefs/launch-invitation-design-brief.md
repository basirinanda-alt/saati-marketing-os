# Design Brief — Saati App Launch Digital Invitation

Copy-paste this entire brief as your prompt. It contains everything needed to design the invitation.

---

## The ask

Design an elegant, mobile-first digital invitation (single HTML file) for the launch of **Saati**, an AI companion app. The experience mimics receiving a physical invitation: a sealed envelope with a wax seal that the guest touches to open, revealing a personalized invitation card.

## Brand — Saati

- **Product**: Saati — an AI companion "that truly listens," built for 2nd-generation immigrant youth who carry two cultures in one heart. Tone: warm, calm, quietly premium. Never techy or loud.
- **Logo**: a hand-brushed enso (zen circle) with three vertical "listening" equalizer bars inside. Enso stroke in gold, bars in sage green.
- **Wordmark**: "Saati" in a serif (Cormorant Garamond or DM Serif Display).
- **Tagline**: *a companion that truly listens* — also: *saati — always here, always listening*

### Color palette (exact hex)

| Role | Hex |
|---|---|
| Cream (background) | #F5F0E8 |
| Cream dark (paper edges) | #E8DCC4 |
| Sage light | #B8D4C8 |
| Sage dark | #6FA08C |
| Amber / gold (primary accent) | #D4872C |
| Amber deep | #B8722A |
| Amber glow (highlight) | #E8B570 |
| Ink | #1B1B1B |
| Text | #2C2C2C |
| Text soft | #6B6B6B |

### Typography

- Display/serif: **Cormorant Garamond** (Google Fonts) — titles, guest name, dates
- Sans: **Jost** (Google Fonts), weights 300/400/500 — body, labels, buttons
- Labels: uppercase, wide letter-spacing (2–4px), small sizes

## Event details

- **Event**: The Launch of Saati
- **Date**: Friday, October 9th, 2026
- **Time**: 7:00 PM (Atlantic time, UTC-3)
- **Venue**: Multi-Purpose Room, Mount Saint Vincent University, 166 Bedford Hwy, Halifax, Nova Scotia
- **Map link**: https://maps.google.com/?q=Mount+Saint+Vincent+University,+166+Bedford+Hwy,+Halifax,+NS

## Experience flow (two scenes)

### Scene 1 — Sealed envelope (landing)
- Cream/paper envelope, centered, on a soft cream background with subtle sage + gold radial washes
- Guest's name written on the envelope front: small uppercase label "Especially for" + name in large serif
- Gold **wax seal** at the flap point with an embossed serif "S" — gently pulsing
- Curved text slowly rotating around the seal: "touch the seal to open"
- Above: "A special invitation awaits" · Below: "Something warm is waiting inside…"
- Entire envelope is tappable (also keyboard-accessible)

### Scene 2 — Opening animation → invitation card
On tap: seal scales up and dissolves → flap rotates open on a 3D hinge (sage-lined inside) → letter rises out of the envelope → scene cross-fades to the invitation card.

Invitation card (max-width 440px, cream, thin gold double border, gold corner flourishes):
1. Saati enso crest (gold stroke, animated sage bars)
2. "You are cordially invited to" (sage, uppercase, letterspaced)
3. "The Launch of **Saati**" — Saati in large serif with a shimmering gold gradient
4. Italic tagline
5. Gold divider with a four-point spark
6. "Especially for" + **guest name** (large serif, sage dark)
7. Short invitation paragraph (warm, 2–3 lines)
8. WHEN / WHERE blocks (gold labels, serif values) + View map / Add to calendar links
9. Live countdown (days/hours/minutes) in gold-tinted tiles
10. Full-width gold gradient RSVP button: "Touch to Reserve My Seat" + soft hint line + small "I'm sorry, I can't make it" decline link
11. Confirmed state: gold wax-seal badge with checkmark, "{FirstName}, your seat is reserved", Add to Calendar button. Declined state: sage seal, "We'll miss you"
12. Footer: "With gratitude · The Saati Team" + italic tagline
- Ambient: small gold petals falling slowly down the viewport

## Technical requirements

- **Single self-contained HTML file** (inline CSS/JS), mobile-first, no frameworks
- **Personalization via URL params**: `?id={invite_token}` looks the guest up in Supabase (name + status); `?n={URL-encoded name}` is a manual override for test links. Fallback "Honoured Guest". Sanitize the name (strip `<>&"`)
- **RSVP**: calls the Supabase `submit_rsvp(p_token, p_status)` RPC via the JS client (`SUPABASE_URL` / `SUPABASE_ANON_KEY` constants at the top of the script). Status = "Confirmed" | "Declined". If Supabase isn't configured or there's no token, simulate success (preview mode)
- **Add to calendar** (Google): event 2026-10-09 22:00Z → 2026-10-10 00:00Z
- **Countdown target**: `2026-10-09T19:00:00-03:00`
- Remember response in localStorage and show confirmed state on revisit
- Card reveal animations must only start after the envelope opens (gate with a body class)

## Backend contract (already built — do not change)

Supabase `guests` table (see `supabase/migrations/`): `id, first_name, last_name, email, phone, invite_token, status, invited_at, opened_at, responded_at, guest_count, meal_preference, notes, checked_in, created_at, updated_at, email_sent, email_message_id, email_open_count, first_opened_at, last_opened_at, email_bounced, reminder_count, last_reminder_at`. RLS is enabled with no policies — the anon key only ever calls `get_guest_by_token(p_token)` (returns name + status, marks `opened_at`), `submit_rsvp(p_token, p_status)` (sets `status` + `responded_at`), and `record_email_open(p_token)` (bumps `email_open_count`, sets `first_opened_at`/`last_opened_at`) — called by the `track-open` Edge Function's tracking pixel. Guests are inserted server-side via `scripts/generate-invites.mjs` using the service role key; emails are sent via `scripts/send-invitations.mjs` + `scripts/lib/send-pipeline.mjs` using Resend, which stamps `email_sent`/`invited_at`/`email_message_id` on success.

A separate `admin/index.html` app (Supabase Auth-gated, see `admin` migration + `admins` table + `is_admin()`) gives `authenticated` admins full `guests` CRUD via one `for all` RLS policy scoped to `is_admin()`; the `anon` role's access is unchanged by this. Its Resend-backed actions (per-guest resend, bulk send invitations/reminders) go through the `admin-send-email` Edge Function so the Resend key never reaches the browser. None of this touches `index.html` or the guest-facing RSVP flow.

All of the above — colors, event date/venue/copy, email subjects, and the Supabase/invite URLs — live in one file, `config/event.json`, and flow out to `config.js`/`theme.css` (browser) and `supabase/functions/_shared/config.mjs` (Edge Functions) via `scripts/sync-config.mjs`. Don't hand-edit hex colors, event copy, or URLs directly into `index.html`, `admin/index.html`, or the Edge Functions — edit the JSON and re-sync. See the README's "Configuration" and "Two runtimes, one template" sections for the full rationale.

## Enso logo SVG (reuse as-is)

```svg
<svg viewBox="-260 -260 520 520" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="goldStroke" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#B8722A"/><stop offset=".5" stop-color="#E8B570"/><stop offset="1" stop-color="#D4872C"/>
    </linearGradient>
  </defs>
  <rect x="-52" y="-38" width="16" height="76" rx="8" fill="#6FA08C" opacity=".85"/>
  <rect x="-8" y="-58" width="16" height="116" rx="8" fill="#6FA08C"/>
  <rect x="36" y="-30" width="16" height="60" rx="8" fill="#6FA08C" opacity=".85"/>
  <path d="M -34 -178 C -114 -176 -180 -116 -190 -38 C -200 46 -162 134 -84 174 C -6 206 94 194 154 138 C 214 76 216 -20 170 -92 C 130 -154 60 -180 -4 -178"
        fill="none" stroke="url(#goldStroke)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
  <ellipse cx="-178" cy="-30" rx="20" ry="26" fill="#B8722A" transform="rotate(-18 -178 -30)"/>
</svg>
```

## Copy (use verbatim)

- Eyebrow: "You are cordially invited to"
- Title: "The Launch of Saati"
- Tagline: "a companion that truly listens"
- Greeting: "Especially for {Name}"
- Body: "Join us for an evening of warmth and quiet wonder as we introduce Saati to the world — an AI companion built for those who carry two cultures in one heart. Be among the very first to meet her."
- RSVP button: "Touch to Reserve My Seat"
- RSVP hint: "One gentle touch is all it takes — your seat will be held with care."
- Decline: "I'm sorry, I can't make it"
- Confirmed: "{FirstName}, your seat is reserved" / "We can't wait to welcome you. An evening to remember awaits on October 9th."
- Declined: "We'll miss you" / "Thank you for letting us know. Saati will be waiting to meet you another day."
- Footer: "With gratitude · The Saati Team" · "saati — always here, always listening"

## Design principles

- Elegance through restraint: generous whitespace, thin gold hairlines, no clutter
- Wedding-invitation formality with a warm, modern soul — never corporate
- Every animation slow and gentle (0.7–1s, soft easing); nothing bounces aggressively
- Must feel premium on a phone screen first; desktop is secondary
