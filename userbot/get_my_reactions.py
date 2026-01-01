from pyrogram import Client
from pyrogram.raw.functions.messages import GetMessagesReactions

api_id = 12345
api_hash = "my_hash"

app = Client("my_account", api_id=api_id, api_hash=api_hash)

def reaction_to_str(r):
    if hasattr(r, "emoticon"):
        return r.emoticon
    if hasattr(r, "document_id"):
        return f"custom:{r.document_id}"
    return str(r)

async def get_my_reaction(peer, msg_id: int, my_user_id: int):
    resp = await app.invoke(GetMessagesReactions(peer=peer, id=[msg_id]))
    for x in resp.updates[0].reactions.results:
        if getattr(x, "chosen_order", None) is not None:
            return reaction_to_str(x.reaction)
    return None

async def get_reactions():
    channel = "username"

    async with app:
        me = await app.get_me()
        peer = await app.resolve_peer(channel)

        results = []
        async for m in app.get_chat_history(channel, limit=10):
            if not m.reactions:
                continue

            r = await get_my_reaction(peer, m.id, me.id)
            if r is not None:
                results.append({"message_id": m.id, "date": m.date.isoformat(), "reaction": r})

        print(f"Found {len(results)} reacted posts")
        for row in results[:10]:
            print(row)
