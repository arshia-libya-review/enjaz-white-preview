# إنجاز — معاينة الواجهة البيضاء (Enjaz white SaaS preview)

Static preview of the F4 white-SaaS design for Enjaz System, both regions:

- `/ly/` — Libya (د.ل)
- `/eg/` — Egypt (ج)
- `/trial/` and `/eg/trial/` — free-trial form (opens WhatsApp with the details)
- `/` — detects region from `localStorage("enjaz_region")`, else timezone (Africa/Cairo → /eg/, otherwise /ly/)

Design tokens: pure white #FFFFFF, surfaces #F8FAFC / #F1F5F9, borders 1px #E2E8F0,
navy #0F172A, muted #475569, CTA olive #3F5E45 (hover #324B37), gold #C5A059 accents only.
Type: Readex Pro + IBM Plex Sans Arabic, RTL, tabular-nums prices, Lucide-style 1.5 stroke icons.

No gradients, no photos, no marquees, no horizontal scroll, no tech jargon on the page.

Built with `build.py` (copy for both dialects lives in `C["ly"]` / `C["eg"]`).
