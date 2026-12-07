import sys, json; sys.path.insert(0, '.')
import stories8 as S, meta8
DAYS = {
 "2026-12-07": ["matthew", "esauhug", "basket", "bethanyperfume", "hundredmen", "weeps"],
 "2026-12-08": ["lordsprayer", "mosesflees", "fish", "split", "simoncyrene", "cliff", "magdalene"],
 "2026-12-09": ["dontworry", "marah", "beholdson", "barnabas", "iam", "gibeon", "anna"],
 "2026-12-10": ["enemies", "whoami", "pilate", "riot", "sentout", "manasseh", "bethlehem"],
 "2026-12-11": ["greatest", "solomondream", "guards", "farewell", "theway", "fourlepers", "isaiah9"],
 "2026-12-12": ["towhom", "abramcall", "weeds", "allthings", "nicodemus2", "jonahplant", "micaiah"],
}
SLOTS = ["07:00", "09:00", "11:00", "13:30", "16:00", "19:00", "20:30"]
END = ["🙋 Got a question about this story? Ask it in the comments, we read them all!",
       "📖 Which Bible story should we make next? Tell us below!",
       "💬 What topic do you want to see next? Drop it in the comments!",
       "🤔 Any question about the Bible? Comment it and we might make a video about it!",
       "✨ Request a story! Comment the Bible character you want to see next.",
       "🙏 Have a question or a prayer request? Leave it in the comments."]
plan = []; n = 0
for day, keys in DAYS.items():
    slots = SLOTS[1:] if day == "2026-12-07" else SLOTS
    assert len(keys) == len(slots), day
    for k, sl in zip(keys, slots):
        title, q, tag = meta8.M[k]; ref = S.STORIES[k]["ref"]
        desc = (f"{q} 👇\n\n📖 {ref}\n\n👍 Tap LIKE if you love Jesus ❤️\n🔔 Subscribe to Pixel Bible for a new Bible story every day\n↗️ Share it with a friend\n\n"
                f"{END[n % 6]}\n\n#shorts #ytshorts #viral #fyp #trending #foryou #Bible #BibleStories #Jesus #God #Christian #Faith #PixelArt #{tag} #BibleShorts")
        plan.append(dict(key=k, at=f"{day}T{sl}:00-05:00", title=title, desc=desc,
                         tags=["Shorts", "Bible", "Bible stories", "Jesus", "Christian", "Faith", "pixel art", tag]))
        n += 1
keys = [p["key"] for p in plan]
assert len(keys) == len(set(keys)) == 41 and set(keys) == set(S.STORIES), (len(keys), set(S.STORIES) - set(keys))
assert all(len(p["title"]) <= 100 for p in plan)
json.dump(plan, open("plan9.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(plan)); print(plan[0]["desc"])
