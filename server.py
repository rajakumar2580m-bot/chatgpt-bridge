"""ChatGPT Bridge: a small, stateless MCP prototype."""
import os
from mcp.server.fastmcp import FastMCP

port = int(os.environ.get("PORT", "10000"))

mcp = FastMCP(
    "ChatGPT Bridge",
    host="0.0.0.0",
    port=port,
    instructions=(
        "A prototype utility connector. It formats creative prompts and "
        "prepares storyboard outlines from text supplied by the user. It does "
        "not generate media, connect to ChatGPT or Muse accounts, or store input."
    ),
    stateless_http=True,
    json_response=True,
)

@mcp.tool()
def get_bridge_status() -> dict:
    """Return current prototype capabilities and limitations."""
    return {
        "name": "ChatGPT Bridge",
        "status": "prototype",
        "available_tools": [
            "get_bridge_status",
            "format_media_prompt",
            "create_storyboard_outline",
        ],
        "does_not_do": [
            "generate images, videos, audio, or music",
            "connect to ChatGPT or Muse accounts",
            "store user prompts or project data",
        ],
        "authentication": "none for this limited public prototype",
    }

@mcp.tool()
def format_media_prompt(
    idea: str,
    media_type: str = "image",
    aspect_ratio: str = "9:16",
    visual_style: str = "realistic",
) -> dict:
    """Format an idea into a prompt draft; does not generate media."""
    idea = idea.strip()
    if not idea:
        raise ValueError("idea must not be empty")
    if len(idea) > 4000:
        raise ValueError("idea must be 4000 characters or fewer")
    media_type = media_type.lower()
    if media_type not in {"image", "video", "audio", "music"}:
        raise ValueError("media_type must be image, video, audio, or music")
    if aspect_ratio not in {"9:16", "16:9", "1:1", "4:5", "3:2"}:
        raise ValueError("Unsupported aspect ratio")
    if len(visual_style) > 120:
        raise ValueError("visual_style must be 120 characters or fewer")
    return {
        "media_type": media_type,
        "aspect_ratio": aspect_ratio,
        "prompt_draft": (
            f"Create a {media_type} concept in {aspect_ratio} aspect ratio. "
            f"Style: {visual_style.strip() or 'unspecified'}. "
            f"Core idea: {idea}. Keep the subject, setting, action, and details consistent."
        ),
        "generated_media": False,
    }

@mcp.tool()
def create_storyboard_outline(story_idea: str, scene_count: int = 4) -> dict:
    """Create a blank scene-by-scene storyboard structure."""
    story_idea = story_idea.strip()
    if not story_idea:
        raise ValueError("story_idea must not be empty")
    if len(story_idea) > 4000:
        raise ValueError("story_idea must be 4000 characters or fewer")
    if not 2 <= scene_count <= 8:
        raise ValueError("scene_count must be between 2 and 8")
    return {
        "story_idea": story_idea,
        "scene_count": scene_count,
        "scenes": [{
            "scene": i,
            "purpose": "Add what happens in this scene",
            "visual_description": "",
            "dialogue": "",
            "image_prompt": "",
            "video_prompt": "",
            "voiceover": "",
        } for i in range(1, scene_count + 1)],
        "note": "Outline template only; no AI-generated story or media is claimed.",
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
