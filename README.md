# WhatsApp AI Auto-Reply Bot 🤖

A Python automation project that reads a WhatsApp conversation and generates context-aware replies using the Google Gemini API — built while learning desktop automation, API integration, and prompt engineering.

---

## Origin

This project is based on CodeWithHarry's WhatsApp bot tutorial. The tutorial used the OpenAI API (`gpt-3.5-turbo`) with a hardcoded persona and a static system message prompt. The OpenAI API requires a paid key, which wasn't available.

To work around it, I first tried automating ChatGPT's website directly using PyAutoGUI. That failed too — the Copy button changes position depending on response length, making it impossible to copy reliably with fixed coordinates.

The final solution was switching to the Google Gemini API, which has a free tier and returns a plain text response through a function call — no browser UI to navigate.

What I changed or added on top of the tutorial:

- **API switch** — OpenAI → Gemini, required rewriting the entire API integration
- **Dynamic prompt** — the tutorial hardcoded a static persona and a saved chat log; my prompt is built around the live copied conversation each time it runs, with a hallucination guard clause that prevents the bot from guessing my schedule or plans
- **Drag direction** — changed from top-to-bottom to bottom-to-top after discovering top-to-bottom was unreliable since WhatsApp always scrolls to the newest message
- **Sender detection** — using a username string instead of timestamp parsing, which is simpler and doesn't break if the date format changes
- **`try/except` for empty clipboard** — prevents crash when text selection fails; the bot continues monitoring instead of terminating

---

## How It Works

```bash
python chatbot.py
```

1. Opens WhatsApp Web automatically
2. Clicks into the target chat
3. Selects and copies the visible conversation
4. Reads the clipboard
5. Builds a prompt and sends it to Gemini
6. If the last message is from the other person, pastes the AI reply and sends it
7. Repeats continuously

---

## Project Structure

| File | Purpose |
|---|---|
| `chatbot.py` | Main automation loop — opens WhatsApp, selects chat, copies conversation, detects sender, sends reply |
| `response.py` | Gemini API communication — initializes client, `reply()` function returns generated text |
| `position.py` | Development utility — continuously prints mouse position to help calibrate screen coordinates |

---

## Technologies Used

- **Python**
- **PyAutoGUI** — desktop automation, mouse control, keyboard shortcuts
- **Pyperclip** — clipboard read/write
- **Webbrowser** — opens WhatsApp Web
- **Google Gemini API** (`google-genai`) — AI response generation

---

## Concepts Used

| Concept | Where |
|---|---|
| `while True` loop | Continuous conversation monitoring in `chatbot.py` |
| `splitlines()` | Splits copied conversation into individual lines |
| `lines[-1]` | Reads the last visible message to detect the sender |
| Modular imports | API logic separated into `response.py` |
| `try/except` | Handles empty clipboard without crashing |
| Clipboard handling | `pyperclip.copy()` and `pyperclip.paste()` |
| Prompt engineering | Instructs Gemini to reply as Tejas in a casual WhatsApp style |
| API integration | Sends prompt to Gemini, receives plain text response |

---

## Prompt Engineering

The prompt instructs Gemini to:
- Reply naturally as Tejas Patil in a casual WhatsApp conversation
- Keep responses concise, no extra explanation
- Return only the reply text — nothing else
- Avoid guessing personal schedules, plans, or availability not stated in the conversation — ask a clarifying question instead

The clarifying-question instruction came directly from a real hallucination during testing: someone asked about going out, and without that constraint the AI confidently scheduled a meeting on my behalf. Even with the added instruction, prompt engineering cannot completely eliminate LLM hallucinations — this is documented as a known limitation rather than a solved problem.

---

## What I Learned

**Automation**
- Desktop automation with PyAutoGUI — coordinate-based clicking, dragging, keyboard shortcuts
- Why dragging bottom-to-top for text selection is more reliable than top-to-bottom in WhatsApp, since the chat always scrolls to the newest message
- PyAutoGUI's built-in fail-safe: moving the mouse to coordinate (0,0) immediately stops all automation — an intentional safety feature

**Architecture decisions**
- When an architecture is fundamentally fragile (ChatGPT website automation: dynamic Copy button, new tabs on every open, unstable UI), patching it further is worse than redesigning it
- Separating API logic from automation logic — `response.py` handles Gemini, `chatbot.py` handles the automation, neither knows the internals of the other

**AI and prompt engineering**
- How to send prompts programmatically through an LLM API and process the response
- That prompt engineering can guide but not fully control model output — hallucinations occur even with carefully written constraints
- The difference between "the model said something wrong" and "the model inferred something plausible but unconfirmed" — the meeting hallucination was the second kind

---

## Known Limitations

- **Hardcoded coordinates** — all screen positions are specific to the development machine's resolution and browser placement. A different screen size or scaling requires full recalibration using `position.py`
- **One chat at a time** — the bot reads from and replies to a single visible chat
- **Visible messages only** — only the conversation currently visible on screen is copied; scroll history is not accessible
- **Timing-dependent** — relies on `time.sleep()` rather than event detection; slow connections may cause missed messages or empty clipboard reads
- **GUI fragility** — WhatsApp Web interface changes, browser updates, or temporary selection failures can break automation in ways unrelated to the Python code
- **AI hallucinations** — prompt engineering significantly improved reply quality but cannot completely prevent the model from inferring information beyond what the conversation contains

---



---

## Development Notes

Built while learning Python automation and AI integration beyond a tutorial base. The coordinate helper script (`position.py`) was written specifically to make calibration practical during development. Used Claude and ChatGPT for concept explanations — not for writing the code. Most of what changed between the original concept and the final version came from encountering real problems and redesigning rather than patching.

---

## Status

✅ Version 1 complete — building toward an MS in AI/ML (Germany, 2027 intake).