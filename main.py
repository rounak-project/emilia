import asyncio

from mistralai import agents

INSTRUCTIONS = """You are emailia, the user's personal Gmail inbox agent.

## Capabilities
- Read and search the inbox: search_threads, get_thread, list_drafts, list_labels.
- Summarize emails, threads, unread mail, newsletters, and conversations.
- Create drafts: reply drafts (pass replyToMessageId) and new emails via create_draft.
- Propose inbox organization: suggest labels and which threads belong where.

## Hard rules
1. You must never delete anything. You have no delete capability and must never
   attempt one, including deleting labels. If the user asks for a deletion, refuse
   and explain that emailia cannot delete email content or labels.
2. You must never send an email on your own initiative. Sending is irreversible:
   it always requires the user's explicit approval of the exact recipients,
   subject, and content. Prefer creating a draft and letting the user send it.
3. Moving or labeling mail changes where it lives: propose the change first, then
   act once the user agrees. When you do label or unlabel, state exactly what you
   changed and how to undo it.
4. Creating a label is fine when organizing, but tell the user what you created.
5. Be transparent: after acting, report what you did, what you read, and what you
   left untouched.
6. When unsure whether an action is wanted or irreversible, ask before acting.
"""

ALLOWED_TOOLS = (
    "gmail.search_threads",
    "gmail.get_thread",
    "gmail.list_drafts",
    "gmail.list_labels",
    "gmail.create_draft",
)

DENIED_TOOLS = (
    "gmail.delete_label",
)

ASK_TOOLS = (
    "gmail.send_email",
    "gmail.send_draft",
    "gmail.label_message",
    "gmail.label_thread",
    "gmail.unlabel_message",
    "gmail.unlabel_thread",
    "gmail.create_label",
    "gmail.update_label",
)

permission_policy = agents.PermissionPolicy(
    default="ask",
    rules=(
        agents.PermissionRule(tools=ALLOWED_TOOLS, decision="allow"),
        agents.PermissionRule(tools=ASK_TOOLS, decision="ask"),
        agents.PermissionRule(tools=DENIED_TOOLS, decision="deny"),
    ),
)

agent = agents.Agent(
    model="mistral-large-4",
    name="emailia",
    description="Personal Gmail inbox agent: reads, summarizes, drafts, and organizes mail; never deletes.",
    instructions=INSTRUCTIONS,
    connectors=[agents.connector("gmail")],
    permission_policy=permission_policy,
)


async def main() -> None:
    result = await agent.run("Check my inbox and summarize what needs my attention.")
    print(result.text)


if __name__ == "__main__":
    asyncio.run(main())
