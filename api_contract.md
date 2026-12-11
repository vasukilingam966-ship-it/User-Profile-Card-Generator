# API contract: Profile Card Generator

## POST /profile
Body (JSON):

    {"name": "Asha Verma", "bio": "Final-year student...", "image_url": "https://..."}

Rules (checked on the server; spaces at both ends are removed first)
| Field | Rule |
|---|---|
| name | required text, 1-60 characters |
| bio | required text, 1-280 characters |
| image_url | required text, at most 500 characters, starts with https:// |

## Replies
| Situation | Status | Body |
|---|---|---|
| Valid | 200 | `{"name": "...", "bio": "...", "image_url": "..."}` (the cleaned values) |
| Invalid fields | 400 | `{"errors": {"name": "Name is required.", "image_url": "Use an https:// address."}}` |
| Not JSON / not an object | 400 | `{"errors": {"form": "Send the profile as a JSON object."}}` |

Return the text as received (after stripping). Do not HTML-escape it on the server: the page shows it with
textContent, which already displays <b>hi</b> as typed. Escaping twice would show &lt;b&gt; on the card.

Why https:// only? An address like javascript:... or data:... could run code or hide content, and http://
images trigger mixed-content warnings on https pages.
