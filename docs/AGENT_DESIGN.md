# LangGraph Agent & Tools — Write-up

(Use this directly for the "brief explanation of your code" section of the video,
and as backup notes in case the assignment doc's questions are graded separately.)

## Role of the LangGraph agent in managing HCP interactions

The agent sits between the rep's free-text chat message and the structured
CRM record. On every message it:

1. Reads the **current form snapshot** (so it knows what's already logged).
2. Decides — via the Groq LLM's function-calling — **which tool(s)** apply:
   a brand-new log, a correction, a materials/sample note, a history lookup,
   or a follow-up suggestion.
3. Executes those tools, which return only the *changed* fields.
4. Merges the changes into the form state and persists it to the database.
5. Produces a short natural-language confirmation back to the rep.

This keeps the LLM out of the business of directly writing to the database or
UI — it only ever proposes structured tool calls, which the backend code
validates and applies. That separation is what makes the system auditable
(every form change traces back to a specific tool call) and safe (the LLM
can't freeform-overwrite fields it wasn't asked to touch).

## The 5 tools

### 1. `log_interaction` (mandatory)
Captures a brand-new interaction from natural language. It uses the LLM's
own entity-extraction (via function-calling arguments) to pull out HCP name,
interaction type, date/time, attendees, topics discussed, sentiment, and
outcomes in one pass — no separate NLP pipeline needed, since Groq's
function-calling *is* the entity extraction here. Only non-empty fields are
returned, so it never blanks out something the rep didn't mention.

### 2. `edit_interaction` (mandatory)
Same field surface as `log_interaction`, but semantically scoped to
corrections against an *existing* log. Because only explicitly-changed
fields are included in its output, merging is a simple dict update — nothing
else on the form is touched. This is what handles "sorry, actually it was
Dr. John, sentiment negative."

### 3. `suggest_followups`
Once there's enough context (topics + outcome), this tool asks the LLM to
propose 2–4 concrete next actions, mirroring the "AI Suggested Follow-ups"
list in the reference screenshot (e.g. scheduling a follow-up, sending a
specific document, adding the HCP to an advisory list).

### 4. `search_hcp_history`
The only tool that hits the database read-side rather than just shaping form
fields — it queries the `interactions` table for past logs matching the HCP
name and summarizes them, so the assistant can answer "what did we discuss
with Dr. Smith last time?" with real history instead of hallucinating it.

### 5. `add_material_sample`
Handles the "Materials Shared" / "Samples Distributed" pill-lists shown in
the mock-up. Appends rather than replaces, since a rep might mention
materials across several chat turns within the same interaction.
