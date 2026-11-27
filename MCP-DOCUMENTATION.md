# ChatGPT Bridge — MCP documentation

**Stage:** Prototype  
**Transport:** MCP Streamable HTTP  
**Endpoint path:** `/mcp`  
**Authentication:** None in this limited public prototype  
**Persistence:** None; tool inputs are processed in memory.

## Available tools

1. `get_bridge_status` — reports prototype capabilities and limitations.
2. `format_media_prompt` — formats a supplied idea into an image, video, audio, or music prompt draft.
3. `create_storyboard_outline` — creates a blank 2–8 scene storyboard structure.

## Important limitations

This prototype does not generate images, video, audio, or music. It does not connect to ChatGPT, Muse, or any third-party media provider. It does not save projects or retain submitted prompts. No paid API is called.

## Tool inputs

### format_media_prompt
- `idea`: required string, maximum 4,000 characters.
- `media_type`: image, video, audio, or music; default image.
- `aspect_ratio`: 9:16, 16:9, 1:1, 4:5, or 3:2; default 9:16.
- `visual_style`: string, maximum 120 characters; default realistic.
- Returns a prompt draft and `generated_media: false`.

### create_storyboard_outline
- `story_idea`: required string, maximum 4,000 characters.
- `scene_count`: integer from 2 to 8; default 4.
- Returns blank fields for purpose, visual description, dialogue, image prompt, video prompt, and voiceover.

### get_bridge_status
- No inputs. Returns status and capability information.

## Access requirements and privacy

No user account or paid plan is required. This prototype has no authentication, so do not submit confidential or sensitive information. The application does not intentionally persist prompts. Hosting providers may process standard operational logs under their own policies.

## Deployment

Deploy as a Python web service with HTTPS. Use `pip install -r requirements.txt` as the build command and `python server.py` as the start command. The server reads the platform-provided `PORT` and exposes MCP at `https://YOUR-HOST/mcp`.

The included Render blueprint requests a free service. Free hosting may sleep when inactive and is not a production uptime guarantee.

## Test prompts

- "Format this idea as a realistic vertical image prompt: a quiet village temple at sunrise."
- "Create a 4-scene storyboard outline for a short Hindi mystery story."
- "Tell me which ChatGPT Bridge prototype tools are currently available."

This is an independent prototype and is not affiliated with or endorsed by OpenAI or Meta.
