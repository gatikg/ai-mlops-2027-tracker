# 7. MCP and skills

## Why MCP exists

Without a standard, N apps connecting to M tools need N × M integrations. The **Model Context Protocol** makes that N + M. It's an open standard, started by Anthropic and now used widely.

- **Host:** the app the person uses, such as an IDE or chat app
- **Client:** the part of the host that talks to one server
- **Server:** exposes your capability

A server offers **tools** (actions the model can call), **resources** (data the app can read) and **prompts** (templates the user picks).

**Transports:** **stdio** for a local process, **Streamable HTTP** for remote. The older HTTP+SSE transport is deprecated.

## What changed in 2026: know this for interviews

The specification dated **2026-07-28** was a big change. Many tutorials still teach the old way.

| Before | Now |
|---|---|
| `initialize` handshake and `Mcp-Session-Id` | **Stateless.** Every request carries its own version and client details |
| Needs sticky sessions or shared storage | Any server copy can answer any request |
| Server asks the client for input mid-connection | Server returns `input_required`, and the client retries with the answer |
| Gateways must read the body | `Mcp-Method` and `Mcp-Name` headers |
| Lists fetched repeatedly | Responses can carry a cache lifetime |
| Tasks experimental in the core | Tasks are an official extension |
| Roots, sampling, logging | Deprecated, supported for at least 12 months |

Need state between calls? Return a handle and take it back as an argument.
Source: [the official announcement](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2026-07-28-spec-ga/index.md)

## Building a good server

- Shape tools around **intent**. Don't wrap every endpoint
- Start **read-only**. Add writes later, with approval
- Validate every argument on the server
- **Tenant scoping:** take the customer id from the verified login, never from a model-supplied argument
- **Auth:** OAuth for remote servers. Check that a token was issued **for your server** (its audience) and by the right issuer. Don't pass a user's token on to other services
- Version it, and test it with the MCP Inspector

## Risks

- **Tool poisoning:** hidden instructions in a tool's description. Read descriptions, pin versions, and review changes.
- **Rug pull:** a safe server changes after you approve it.
- **Tool composition:** two harmless tools together become harmful, like "read private file" plus "fetch URL".
- **Untrusted results:** treat everything a tool returns as data, not instructions.

## MCP, API, CLI or skill?

| Use | When |
|---|---|
| Plain function or API call | One app, one integration. MCP is unnecessary |
| **MCP server** | Several AI apps need the same capability |
| CLI tool | A coding agent with a shell. Often uses fewer tokens |
| **Skill** | The agent needs know-how, not access |

## Skills

A **skill** is a folder with a `SKILL.md` (name, description, instructions) plus optional scripts. The agent sees only the name and description until it needs the rest (**progressive disclosure**), so many skills cost little.

Write one when you've explained the same procedure three times. Make the description say *when* to use it. Read any skill before installing it, because it can include code that runs on your machine.

**Build:** an MCP server over your own project database with three read-only tools.
