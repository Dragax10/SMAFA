# Social media AFA posts

Our go-to place for designing Africa First Assist (AFA) social media posts.
**Goal:** every post looks like it belongs to one family. No one-off designs.

## How it works
1. `CHARTER.md` holds the rules: colours, type, grid, logo use, tone of voice.
2. `templates/` holds the reusable post layouts that follow the charter.
3. `posts/` holds each finished post, in a folder named `YYYY-MM-DD-topic/`.
4. Every new post is checked against the charter before it ships.

## Agents
The Design Studio agents live in `.claude/agents/`, so any Claude Code session
opened on this repo can use them:
- **ui-designer**: designs posts from the charter and templates
- **critic**: checks each post against the charter and for accessibility
- **strategy**: sets the goal and message of a post or campaign
- **ops**: plans the content calendar and tracks status
- **scribe** and **research**: meeting notes and audience research
