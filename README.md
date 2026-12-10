# Mihad · مهاد — NIT Onboarding Assistant

Onboarding guide and assistant for new employees of Nesma Infrastructure & Technology (NIT), in Arabic, English and Urdu.

- Three joining paths: local employees, overseas employees, sponsorship transfer.
- Step-by-step journey, frequent questions with smart search, and a chat.
- Inside Claude the chat is answered by AI; on the hosted site it answers from the closest frequent question.

## Edit and rebuild
- `src/kb.txt` — what the assistant knows
- `src/faq.json` — frequent questions (ar / en / ur)
- `src/page_tpl.html` — page design and journey steps

```
python3 build.py   # writes index.html
```

Static site: `index.html` is the whole page (no build step needed to host).

---
Designed and built by **Sara Alqahtani** (سارة القحطاني), Employee Experience, NIT. © 2026 Sara Alqahtani.
