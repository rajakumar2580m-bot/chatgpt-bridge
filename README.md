# ChatGPT Bridge

An independent prototype exploring an MCP connector for creative text workflows.

## Current status

This repository contains an early text-only MCP prototype:
- connector status tool;
- media-prompt formatter;
- blank scene-by-scene storyboard outline generator.

It does **not** generate images, video, audio, or music. It does not connect to ChatGPT or Muse accounts, call paid APIs, or save user projects.

## Run locally

Python 3.11 or newer is recommended.

```bash
pip install -r requirements.txt
python server.py
```

The Streamable HTTP MCP endpoint is served at `/mcp`. The process uses the `PORT` environment variable when deployed.

## Deploy a prototype

The included `render.yaml` describes a free Render web service. Free services can sleep after inactivity; the first request may take time to wake. Deployment requires an account and acceptance of the hosting provider's current terms.

See [MCP-DOCUMENTATION.md](MCP-DOCUMENTATION.md) for tools, inputs, outputs, limitations, privacy notes, and test prompts.

## Project policies
- [Privacy Policy](privacy-policy.html)
- [Terms of Use](terms-of-service.html)

This is an independent project and is not affiliated with or endorsed by OpenAI or Meta.
