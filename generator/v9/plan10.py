import sys, json; sys.path.insert(0, '.')
import stories8 as S, meta10
DAYS = {
 "2026-12-14": ["lostcoin", "asa", "saltlight", "stars", "fellback", "ebenezer", "goodshepherd"],
 "2026-12-15": ["midnight", "sarahlaugh", "vine", "lydia", "herodmock", "saltwater", "door"],
 "2026-12-16": ["plank", "jethro", "sift", "abigail", "love13", "nineveh", "lamb"],
 "2026-12-17": ["foxes", "bargain", "increase", "angelstorm", "fleece", "finished", "psalm23"],
 "2026-12-18": ["separate", "daughters", "cannotstop", "potter", "myhouse", "agabus", "wordflesh"],
 "2026-12-19": ["eagles", "melchizedek", "gocommission", "field", "jabez", "habakkuk", "shepherds"],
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
    assert len(keys) == 7
    for k, sl in zip(keys, SLOTS):
        if k in meta10.M:
            title, q, tag = meta10.M[k]; ref = S.STORIES[k]["ref"]
            desc = (f"{q} 👇\n\n📖 {ref}\n\n👍 Tap LIKE if you love Jesus ❤️\n🔔 Subscribe to Pixel Bible for a new Bible story every day\n↗️ Share it with a friend\n\n"
                    f"{END[n % 6]}\n\n#shorts #ytshorts #viral #fyp #trending #foryou #Bible #BibleStories #Jesus #God #Christian #Faith #PixelArt #{tag} #BibleShorts")
            plan.append(dict(key=k, at=f"{day}T{sl}:00-05:00", title=title, desc=desc, tags=["Shorts", "Bible", "Bible stories", "Jesus", "Christian", "Faith", "pixel art", tag]))
        else:
            plan.append(dict(key=k, at=f"{day}T{sl}:00-05:00", reuse=True))
        n += 1
keys = [p["key"] for p in plan]
assert len(keys) == len(set(keys)) == 42 and set(keys) - {"asa", "saltwater"} == set(meta10.M)
json.dump(plan, open("plan10.json", "w"), ensure_ascii=False, indent=1); print("ok")
