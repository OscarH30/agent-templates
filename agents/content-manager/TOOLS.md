# Suggested tools

Connect each one through your platform's connector screen or the tool's own sign-in.
Check current prices on the vendor's page. Nothing here is required except a place to
talk.

| Need | Suggested | Notes |
|---|---|---|
| Publish everywhere | **Buffer** | One connection for LinkedIn, Instagram, TikTok, YouTube, X, Facebook, Threads, Bluesky, Pinterest, Mastodon and Google Business. MCP: `https://mcp.buffer.com/mcp`. The free plan holds 10 scheduled posts per channel |
| | **Postiz** | Open source, hosted or on your own server, with an MCP. Self-hosting means your own developer app on each platform, and TikTok must audit it before public posting |
| | Platform connectors, such as Composio | Fine for LinkedIn alone. Check that video and documents work before promising them |
| Recording | Phone camera, Zoom, Riverside, or a voice recorder | Must export the file. An SRT saves transcribing |
| Edit clips | **ffmpeg** plus the script in `video-edit` | Free and local. Needs an agent with a shell |
| Transcribe | **faster-whisper** | Free and local: `pip install faster-whisper`. Python 3.9 or newer |
| Motion graphics (optional) | HyperFrames | Titles, diagrams and animated scenes. Needs Node 22 and ffmpeg |
| Edit without a shell | Descript, CapCut or similar | The agent writes the edit sheet; a person makes the cuts |
| Files and photos | Google Drive, Dropbox, or a folder | One folder of owned photos with captions |
| Find the week's stories | Calendar, meeting notes, project tracker | Read-only is enough |
| News | Web search | |
| Numbers | The scheduler's analytics, or platform exports | |

**What the agent must be able to do**

| Your agent | What works |
|---|---|
| Has a shell and files (Claude Code, or an agent on your own machine) | Everything |
| Has connectors but no shell | Everything except local video cutting. Use a video tool or the edit sheet |
| Chat only | Interview, writing and checking. The owner posts |

Never paste a password or key in chat. Give each company its own agent and its own
connections.
