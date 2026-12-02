# emailia

Your personal Gmail inbox agent, built with the [Mistral Agents SDK](https://docs.mistral.ai/studio/agents/).

emailia reads and searches your inbox, summarizes mail, creates drafts, and proposes
inbox organization — and it can never delete anything.

## Permissions

emailia connects to Gmail through the Mistral `gmail` connector and enforces a
permission policy at the tool level:

| Tools | Decision |
| --- | --- |
| `search_threads`, `get_thread`, `list_drafts`, `list_labels`, `create_draft` | **allow** — run automatically |
| `send_email`, `send_draft`, `label_message`, `label_thread`, `unlabel_message`, `unlabel_thread`, `create_label`, `update_label` | **ask** — wait for your approval |
| `delete_label` | **deny** — always refused |
| anything else (now or in the future) | **ask** — safe default |

Sending is irreversible, so it always asks. The Gmail connector exposes no
message-deletion tools at all, so emailia physically cannot delete your mail.

## Try it

```bash
uv sync
export MISTRAL_API_KEY=...
uv run --env-file .env python main.py   # one-shot inbox summary
```

## Deploy it

```bash
mistral agents deploy
```

Because the agent only uses configuration (model, instructions, permission policy,
named connectors), the platform registers it without a build. The deployment is
hardened automatically since emailia acts on behalf of the session user.

## Update it

Edit `main.py`, commit, push, and run `mistral agents deploy` again.
