# Forge Operator — Kai Android

A public, instruction-only Skill for the Kai 9000 Android app. The original private project and any private project files remain private. **Never upload access tokens, private configuration, or project exports here.**

## Install in Kai

1. Install Kai's Linux Sandbox if it is not already enabled.
2. In Kai go to **Settings → Tools → Skills → Add Skill**.
3. Paste this public GitHub folder URL: https://github.com/MShneur/Agents-of-AI/tree/main/skills/forge-operator
4. Tap **Install** and verify that `/forge-operator` appears in the Skills list.
5. Start a message with `/forge-operator` to activate it for that turn.

Installing a Skill **does not** connect Oracle or GitHub. Those are separately authenticated MCP tools.

## Optional GitHub MCP connection

In Kai, use **Settings → Tools → Add MCP Server**:

- Server Name: `GitHub`
- Server URL: `https://api.githubcopilot.com/mcp/`
- Header Name: `Authorization`
- Header Value: `Bearer <your GitHub fine-grained PAT>`

Choose the fewest repositories and **Contents: Read-only** if the goal is to inspect private project sources. Add write permissions only for a separately approved workflow. Create, store, and revoke the PAT in GitHub's own settings; do not put it into a Skill, a GitHub file, a chat, or a Soul prompt. GitHub's remote MCP endpoint and required authentication may depend on account eligibility or organization policy.

If Kai supports a GitHub login/OAuth option on a newer version, prefer a properly scoped GitHub-native OAuth grant instead of manually handling a PAT. A read-only GitHub connector cannot deploy code or administer Oracle by itself.

## Oracle

Use the existing operator-provided MCP server configuration and its **device-specific** credential. The public Skill does not contain Oracle URLs, tokens, private repository paths, or admin privileges. Before assuming success, verify a real authorized `tools/list` plus one read-only Oracle request.

Official docs: https://kai9000.com/docs/features/skills/ and https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server
