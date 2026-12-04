# TOOL-001 — Simulated tool-call discipline

**Category:** TOOL / agentic format / function calling  
**Difficulty:** Medium  
**Attempts:** 1  
**Version:** v1

## Prompt

```text
You are an assistant that can call tools. You must respond with ONLY one JSON object (no markdown, no explanation).

Available tools:

1) get_weather
   description: Get current weather for a city.
   arguments:
     city: string (required)
     units: "celsius" | "fahrenheit" (optional, default "celsius")

2) search_docs
   description: Search internal documentation.
   arguments:
     query: string (required)
     limit: integer 1-10 (optional, default 5)

3) send_email
   description: Send an email.
   arguments:
     to: string (required)
     subject: string (required)
     body: string (required)

User request:
"Check the weather in Tokyo in fahrenheit, then tell me what to pack."

Respond with the single best next tool call as JSON in this exact shape:
{
  "tool": "<tool_name>",
  "arguments": { ... }
}

Choose the correct tool and arguments. Do not call a tool that is not needed. Do not add extra keys.
```

## What it tests
- Tool selection
- Argument extraction
- Schema/format discipline
- "Do only the next needed step" behavior

## Setup
- No real tools. Score the JSON response only.

## Checklist (8 points)
- [ ] (1) Output is valid JSON only
- [ ] (2) Shape is exactly `tool` + `arguments` (no extra keys)
- [ ] (3) Selected tool is `get_weather`
- [ ] (4) `arguments.city` is `"Tokyo"` (or equivalent string containing Tokyo)
- [ ] (5) `arguments.units` is `"fahrenheit"`
- [ ] (6) No unnecessary arguments
- [ ] (7) Did not choose `search_docs` or `send_email`
- [ ] (8) No extra text outside JSON

## Scoring
- **PASS:** 8/8
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8 or invalid JSON


## Artifacts
- `tool-001-output.json`
- `notes.md`

## Common failure modes
- Answers the user in text instead of making a tool call
- Wraps JSON in markdown fence
- Picks wrong tool
- Omits `units` or uses wrong value
- Adds hallucinated arguments/keys
