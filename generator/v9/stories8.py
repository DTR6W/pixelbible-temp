# Stories for generator v8. Format notes:
#  cast spec: "Name x [f] [s1.8] [y260] t<sec>:<pose> ... w<x>@<t0>-<t1>"  (f = face left)
#  n: narration; " | " splits narration around character lines (narrator never overlaps a character)
#  lines: [(Speaker, text)] spoken in order after each narration part
STORIES = {}
def S(key, ref, word, lesson, scenes, mood="warm"):
    STORIES[key] = dict(key=key, ref=ref, word=word, lesson=lesson, scenes=scenes, mood=mood)
def sc(t, env, cast, n, lines=(), props=(), cam="push", **kw):
    d = dict(t=t, env=env, cast=list(cast), n=n, lines=list(lines), props=list(props), cam=cam); d.update(kw); return d

TOWN = ["town"]
OLIVE = [("olive", 22), ("olive", 160)]

S("towhom", "John 6", "Stay", "When everyone walks away, stay with Jesus. If you're staying,", [
 sc(("THOUSANDS", "WALKED AWAY"), "golden", ["Jesus 90 t0:talk", "Fisherman 40 f t0:walk w-20@0.3-3", "Woman 140 t0:walk w200@0.5-3", "Peter 120 f t0:look_up"],
    "Thousands of people turned their backs on Jesus, and walked away.", props=TOWN, cam="snap", kw=["THOUSANDS", "AWAY"]),
 sc(("THE CROWD", "LOVED HIM"), "day", ["Jesus 90 t0:welcome", "Boy 40 t0:cheer", "Woman 140 f t0:cheer", "Elder 20 t0:praise"],
    "The day before, he had fed five thousand people. Everyone wanted to follow him.", props=TOWN, cam="push", kw=["FIVE", "EVERYONE"]),
 sc(("TOO", "HARD"), "dusk", ["Jesus 70 t0:talk", "Pharisee 140 f t0:cross_arms", "Fisherman 120 f t1:point"],
    "But when he taught them hard truths, they complained:", [("Fisherman", "This teaching is too hard! Who can accept it?")], props=TOWN, cam="pull", kw=["HARD"]),
 sc(("WILL YOU", "LEAVE TOO?"), "dusk", ["Jesus 70 t0:talk", "Peter 120 f t0:idle", "John 150 f t0:idle"],
    "Jesus turned to his twelve disciples, and asked:", [("Jesus", "Do you want to leave too?")], props=OLIVE, cam="push2", kw=["LEAVE"]),
 sc(("TO WHOM", "SHALL WE GO?"), "golden", ["Jesus 70 t0:idle t3:welcome", "Peter 120 f t0:kneel", "John 150 f t1:pray"],
    "Peter answered: | And he stayed.", [("Peter", "Lord, to whom shall we go? You have the words of eternal life.")], props=OLIVE, cam="push", kw=["ETERNAL", "STAYED"]),
], mood="warm")

PALMS = [("palm", 20), ("palm", 162)]
TENTS = [("tent", 30), ("tent", 152)]
TEMPLE = [("pillars",)]
PAL = [("pillars",), ("throne", 150)]

# ============================ JESUS ============================
S("matthew", "Matthew 9", "Chosen", "Jesus chooses the people everyone else rejects. If he chose you,", [
 sc(("JESUS PICKED", "A TAX COLLECTOR"), "day", ["Jesus 60 t0:point", "Fisherman 130 f t0:look_up t1.5:raise"],
    "Out of everyone in town, Jesus walked up to the most hated man, and said:", [("Jesus", "Follow me.")], props=TOWN, cam="snap", kw=["HATED"]),
 sc(("THE MOST", "HATED MAN"), "day", ["Fisherman 90 t0:talk", "Woman 40 t0:cross_arms", "Elder 145 f t0:point"],
    "Matthew collected taxes for Rome, and took extra for himself. People called him a traitor and a thief.", props=TOWN, cam="push", kw=["TRAITOR", "THIEF"]),
 sc(("HE LEFT", "EVERYTHING"), "golden", ["Fisherman 60 t0:walk w100@0-2.5", "Jesus 140 f t0:welcome"],
    "Matthew got up, left his money on the table, and followed Jesus.", props=[("table", 30)], cam="pull", kw=["LEFT", "FOLLOWED"]),
 sc(("WHY EAT", "WITH SINNERS?"), "house", ["Pharisee 40 t0:point", "Jesus 100 t0:talk", "Fisherman 145 f t0:eat"],
    "The religious leaders were shocked. Jesus answered: | That is why he came.", [("Jesus", "It is not the healthy who need a doctor, but the sick.")], props=[("table", 120)], cam="push", kw=["SICK"]),
])
S("jesuskids", "Mark 10", "Amen", "Jesus always has time for you, no matter how small you feel. If you believe it,", [
 sc(("JESUS GOT", "ANGRY!"), "golden", ["Jesus 70 t0:point", "Peter 130 f t0:cower"],
    "Jesus was angry with his own disciples. Here is why.", props=OLIVE, cam="snap", kw=["ANGRY"]),
 sc(("GO AWAY,", "KIDS!"), "day", ["Peter 60 t0:shout", "Boy 120 f t0:look_up", "Girl 150 f t0:hide_face"],
    "Parents brought their children to Jesus, but the disciples tried to send them away:", [("Peter", "The teacher is too busy for children!")], props=TOWN, cam="push", kw=["CHILDREN"]),
 sc(("LET THEM", "COME TO ME"), "golden", ["Jesus 70 t0:welcome", "Boy 115 f t1:cheer", "Girl 145 f t1.5:cheer"],
    "Jesus said:", [("Jesus", "Let the little children come to me. Do not stop them!")], props=OLIVE, cam="push2", kw=["CHILDREN"]),
 sc(("HE HUGGED", "THEM"), "golden", ["Jesus 80 t0:hug", "Boy 110 f t0:hug", "Girl 140 f t0:cheer"],
    "Then he took the children in his arms, and blessed them, one by one.", props=OLIVE, cam="pull", kw=["BLESSED"]),
])
S("weeps", "Luke 19", "Jesus", "Jesus cries for the people he loves, and that includes you. If you feel loved,", [
 sc(("JESUS", "CRIED"), "golden", ["Jesus 90 t0:hide_face"],
    "Everyone was cheering, and Jesus started crying.", props=[("wall",)], cam="snap", kw=["CRYING"]),
 sc(("A KING'S", "WELCOME"), "day", ["Jesus 90 t0:welcome", "Boy 40 t0:cheer", "Woman 140 f t0:cheer"],
    "Huge crowds were praising him as he came near Jerusalem.", props=[("wall",)], cam="push", kw=["PRAISING"]),
 sc(("HE SAW", "THE CITY"), "dusk", ["Jesus 90 t0:look_up t2:hide_face"],
    "But when he saw the city, he wept over it, and said:", [("Jesus", "If only you knew what would bring you peace.")], props=[("wall",)], cam="push2", kw=["WEPT", "PEACE"]),
 sc(("HE CRIED", "FOR THEM"), "dusk", ["Jesus 90 t0:pray"],
    "He knew many would reject him. He cried, not for himself, but for them.", props=[("wall",)], cam="pull", kw=["THEM"]),
])
S("lordsprayer", "Luke 11", "Amen", "This is the prayer Jesus gave us. Say it today. If you prayed it,", [
 sc(("TEACH US", "TO PRAY"), "dawn", ["Peter 130 f t0:talk", "Jesus 60 t0:pray"],
    "The disciples saw Jesus praying, and one of them asked:", [("Peter", "Lord, teach us to pray.")], props=OLIVE, cam="snap", kw=["PRAY"]),
 sc(("OUR", "FATHER"), "dawn", ["Jesus 90 t0:point_up", "Peter 40 t0:kneel", "John 145 f t0:kneel"],
    "Jesus said: when you pray, say:", [("Jesus", "Our Father in heaven, holy is your name.")], props=OLIVE, cam="push", kw=["FATHER"]),
 sc(("DAILY", "BREAD"), "golden", ["Jesus 90 t0:hands", "Peter 40 t0:pray", "John 145 f t0:pray"],
    "", [("Jesus", "Give us today our daily bread, and forgive us, as we forgive others.")], props=OLIVE, cam="push2", kw=["FORGIVE"]),
 sc(("SIMPLE", "AND REAL"), "golden", ["Jesus 90 t0:welcome", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "No fancy words. Just a child, talking to his Father.", props=OLIVE, cam="pull", kw=["FATHER"]),
])
S("dontworry", "Matthew 6", "Trust", "God feeds the birds, and he will take care of you. If you trust him,", [
 sc(("LOOK AT", "THE BIRDS"), "day", ["Jesus 90 t0:point_up", "Woman 40 t0:look_up", "Boy 145 f t0:look_up"],
    "Jesus pointed at the birds in the sky, and said:", [("Jesus", "They don't plant or harvest, yet your Father feeds them.")], props=[("tree", 160)], cam="snap", kw=["BIRDS"]),
 sc(("WORRIED", "ABOUT TOMORROW"), "dusk", ["Fisherman 90 t0:hide_face"],
    "People were worried about food, clothes, and money. Just like us.", props=TOWN, cam="push", kw=["WORRIED"]),
 sc(("ARE YOU NOT", "WORTH MORE?"), "golden", ["Jesus 70 t0:talk", "Fisherman 130 f t0:look_up"],
    "Jesus asked:", [("Jesus", "Are you not much more valuable than the birds?")], props=[("tree", 160)], cam="push2", kw=["VALUABLE"]),
 sc(("SEEK GOD", "FIRST"), "golden", ["Jesus 90 t0:welcome", "Woman 40 t0:pray", "Fisherman 145 f t0:pray"],
    "Seek God first, he said, and everything you need will be given to you.", props=[("tree", 160)], cam="pull", kw=["FIRST"]),
])
S("weeds", "Matthew 13", "Wheat", "God sees the good in you, and he will make it right in the end. If you believe it,", [
 sc(("AN ENEMY", "AT NIGHT"), "night", ["Villain 90 t0:walk w60@0-3"],
    "In the middle of the night, an enemy crept into a farmer's field, and secretly planted weeds.", cam="snap", kw=["ENEMY", "WEEDS"]),
 sc(("WEEDS", "EVERYWHERE!"), "day", ["Fisherman 60 t0:point", "Elder 130 f t0:look_up"],
    "When the wheat grew, the workers ran to the farmer:", [("Fisherman", "Sir, the field is full of weeds!")], cam="push", kw=["WEEDS"]),
 sc(("PULL THEM", "OUT?"), "day", ["Elder 70 t0:talk", "Fisherman 130 f t0:dig"],
    "The farmer said:", [("Elder", "No! You might pull up the wheat too. Let both grow until the harvest.")], cam="push2", kw=["HARVEST"]),
 sc(("THE HARVEST", "IS COMING"), "golden", ["Jesus 90 t0:point_up", "Fisherman 40 t0:look_up"],
    "Jesus said: at the end, God will separate them, and the righteous will shine like the sun.", cam="pull", kw=["SHINE"]),
], mood="tense")
S("bethanyperfume", "John 12", "Worth It", "Nothing you give to Jesus is ever wasted. If you agree,", [
 sc(("A YEAR'S PAY", "ON HIS FEET"), "house", ["Woman 70 t0:kneel", "Jesus 120 f t0:idle"],
    "She broke open a jar of perfume worth a whole year's pay, and poured it on Jesus' feet.", props=[("table", 140)], cam="snap", kw=["WHOLE", "YEAR'S"]),
 sc(("THE HOUSE", "SMELLED SWEET"), "house", ["Woman 70 t0:kneel", "Jesus 120 f t0:welcome", "Peter 160 f t0:look_up"],
    "Mary wiped his feet with her hair, and the whole house was filled with the smell.", props=[("table", 140)], cam="push", kw=["HAIR"]),
 sc(("WHAT A", "WASTE!"), "house", ["Villain 140 f t0:point", "Woman 60 t0:hide_face"],
    "But Judas complained:", [("Villain", "Why wasn't this sold, and the money given to the poor?")], props=[("table", 100)], cam="push2", kw=["WASTE"]),
 sc(("LEAVE HER", "ALONE"), "house", ["Jesus 90 t0:point", "Woman 40 t0:pray", "Villain 145 f t0:cross_arms"],
    "Jesus answered:", [("Jesus", "Leave her alone. She did this to prepare me for my burial.")], props=[("table", 140)], cam="pull", kw=["ALONE"]),
])
S("pilate", "Matthew 27", "Truth", "You can't wash your hands of Jesus. Everyone must decide. If you choose him,", [
 sc(("HE WASHED", "HIS HANDS"), "palace", ["Governor 90 t0:hands", "Soldier 145 f t0:idle"],
    "The most powerful man in Judea washed his hands in front of everyone, and said:", [("Governor", "I am innocent of this man's blood.")], props=PAL, cam="snap", kw=["INNOCENT"]),
 sc(("WHAT IS", "TRUTH?"), "palace", ["Governor 120 f t0:talk", "Jesus 60 t0:idle"],
    "Pilate had questioned Jesus. He found nothing wrong with him, and asked:", [("Governor", "What is truth?")], props=PAL, cam="push", kw=["TRUTH"]),
 sc(("CRUCIFY", "HIM!"), "day", ["Villain 60 t0:shout", "Pharisee 120 f t0:shout", "Governor 150 f t0:hide_face"],
    "But the crowd kept shouting:", [("Crowd", "Crucify him!")], props=[("wall",)], cam="push2", kw=["CRUCIFY"], quake=(0.5, 1.2)),
 sc(("HE KNEW", "THE TRUTH"), "palace", ["Governor 90 t0:hide_face"],
    "Pilate knew Jesus was innocent. But he was afraid, so he gave the crowd what they wanted.", props=PAL, cam="pull", kw=["INNOCENT", "AFRAID"]),
], mood="tense")
S("simoncyrene", "Mark 15", "Amen", "Sometimes God lets us carry something for Jesus. If you would carry it,", [
 sc(("FORCED TO", "CARRY THE CROSS"), "day", ["Soldier 50 t0:point", "Fisherman 120 f t0:carry"],
    "A stranger was walking into the city, when a soldier grabbed him and shouted:", [("Soldier", "You! Carry this cross!")], props=[("cross", 150)], cam="snap", kw=["STRANGER", "CROSS"]),
 sc(("JESUS", "FELL"), "day", ["Jesus 90 t0:kneel", "Soldier 145 f t0:point"],
    "Jesus had been beaten so badly, he could no longer carry it himself.", props=[("wall",)], cam="push", kw=["BEATEN"]),
 sc(("SIMON FROM", "CYRENE"), "golden", ["Fisherman 70 t0:carry w110@0-3", "Jesus 140 f t0:walk"],
    "His name was Simon. He carried the cross all the way to the hill, right behind Jesus.", props=[("wall",)], cam="pull", kw=["SIMON"]),
 sc(("HIS FAMILY", "BELIEVED"), "golden", ["Fisherman 90 t0:pray", "Boy 140 f t0:pray"],
    "Years later, the Bible names his sons as followers of Jesus. That day changed his family forever.", props=TOWN, cam="push", kw=["FOREVER"]),
])
S("beholdson", "John 19", "Love", "Even on the cross, Jesus was taking care of the people he loved. If you feel his love,", [
 sc(("HIS LAST", "GIFT"), "storm", ["Mary 50 t0:hide_face", "John 140 f t0:look_up"],
    "Dying on the cross, Jesus looked down, and saw his mother.", props=[("cross", 95)], cam="snap", kw=["MOTHER"]),
 sc(("WOMAN,", "HERE IS YOUR SON"), "storm", ["Mary 50 t0:look_up", "John 140 f t0:look_up"],
    "He said to her:", [("Jesus", "Woman, here is your son.")], props=[("cross", 95)], cam="push", kw=["SON"]),
 sc(("HERE IS", "YOUR MOTHER"), "storm", ["Mary 50 t0:look_up", "John 140 f t0:kneel"],
    "Then he told his friend John:", [("Jesus", "Here is your mother.")], props=[("cross", 95)], cam="push2", kw=["MOTHER"]),
 sc(("JOHN TOOK", "HER HOME"), "dusk", ["John 70 t0:hug", "Mary 110 f t0:hug"],
    "From that moment, John took Mary into his home, and cared for her like his own mother.", props=TOWN, cam="pull", kw=["HOME"]),
])
S("iam", "John 8", "I Am", "Jesus is not just a teacher. He is God. If you believe it,", [
 sc(("THEY GRABBED", "STONES!"), "temple", ["Pharisee 60 t0:shout", "Villain 130 f t0:strike"],
    "Jesus said one sentence, and the crowd grabbed stones to kill him.", props=TEMPLE, cam="snap", kw=["STONES"], quake=(0.4, 1.0)),
 sc(("YOU'RE NOT", "EVEN 50!"), "temple", ["Pharisee 120 f t0:laugh", "Jesus 60 t0:idle"],
    "Jesus said Abraham was glad to see his day. The leaders mocked him:", [("Pharisee", "You are not even fifty, and you have seen Abraham?")], props=TEMPLE, cam="push", kw=["ABRAHAM"]),
 sc(("BEFORE", "ABRAHAM..."), "temple", ["Jesus 90 t0:point_up"],
    "Jesus answered:", [("Jesus", "Before Abraham was born, I am!")], props=TEMPLE, cam="push2", kw=["ABRAHAM"], flash=[1.2]),
 sc(("GOD'S OWN", "NAME"), "temple", ["Pharisee 45 t0:cower", "Jesus 100 t0:idle t1:walk w145@1-3.5"],
    "I am is God's own name, from the burning bush. They understood exactly what he meant. But Jesus slipped away.", props=TEMPLE, cam="pull", kw=["NAME"]),
], mood="tense")
S("sentout", "Luke 10", "Heaven", "The best news is not what you can do. It's that God knows your name. If you believe it,", [
 sc(("72 CAME BACK", "SHOUTING!"), "golden", ["Peter 50 t0:cheer", "John 140 f t0:cheer", "Jesus 95 t0:welcome"],
    "Seventy two disciples ran back to Jesus, shouting with joy:", [("Peter", "Lord, even demons obey us in your name!")], props=OLIVE, cam="snap", kw=["JOY"]),
 sc(("SENT IN", "PAIRS"), "day", ["Peter 60 t0:walk w30@0-3", "John 100 t0:walk w70@0-3"],
    "Jesus had sent them out two by two, with no money and no bag, to heal and to preach.", props=TOWN, cam="push", kw=["PAIRS"]),
 sc(("MIRACLES", "HAPPENED"), "day", ["John 60 t0:raise", "Elder 120 f t0:cheer"],
    "And it worked. The sick were healed, and whole towns heard about Jesus.", props=TOWN, cam="push2", kw=["HEALED"]),
 sc(("REJOICE", "FOR THIS"), "golden", ["Jesus 90 t0:point_up", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "But Jesus said:", [("Jesus", "Don't rejoice that demons obey you. Rejoice that your names are written in heaven.")], props=OLIVE, cam="pull", kw=["HEAVEN"]),
])
S("enemies", "Matthew 5", "Love", "Loving your enemy is the hardest command, and the most powerful. If you will try,", [
 sc(("LOVE YOUR", "ENEMIES?!"), "day", ["Jesus 90 t0:talk", "Fisherman 40 t0:shout", "Woman 145 f t0:hide_face"],
    "Jesus said something that shocked the whole crowd.", props=[("tree", 160)], cam="snap", kw=["SHOCKED"]),
 sc(("HATE YOUR", "ENEMY?"), "day", ["Pharisee 90 t0:talk"],
    "They had always heard: love your friends, and hate your enemies.", props=TOWN, cam="push", kw=["HATE"]),
 sc(("PRAY FOR", "THEM"), "golden", ["Jesus 90 t0:welcome", "Fisherman 40 t0:look_up"],
    "But Jesus said:", [("Jesus", "Love your enemies, and pray for those who hurt you.")], props=[("tree", 160)], cam="push2", kw=["ENEMIES", "PRAY"]),
 sc(("LIKE YOUR", "FATHER"), "golden", ["Jesus 90 t0:point_up", "Woman 40 t0:pray", "Fisherman 145 f t0:pray"],
    "God sends sunshine and rain on good and bad people alike. Love like that, and you look like your Father.", props=[("tree", 160)], cam="pull", kw=["FATHER"]),
])
S("greatest", "Mark 12", "Love", "Love God with everything, and love the people around you. If you will,", [
 sc(("THE MOST", "IMPORTANT RULE"), "temple", ["Pharisee 120 f t0:talk", "Jesus 60 t0:idle"],
    "There were over six hundred rules in God's law. A teacher asked Jesus:", [("Pharisee", "Which commandment is the most important?")], props=TEMPLE, cam="snap", kw=["SIX", "HUNDRED"]),
 sc(("LOVE GOD", "WITH EVERYTHING"), "temple", ["Jesus 90 t0:point_up"],
    "Jesus answered:", [("Jesus", "Love the Lord your God with all your heart, soul, mind, and strength.")], props=TEMPLE, cam="push", kw=["ALL"]),
 sc(("AND YOUR", "NEIGHBOR"), "temple", ["Jesus 90 t0:welcome", "Woman 40 t0:look_up", "Boy 145 f t0:look_up"],
    "Then he added:", [("Jesus", "And love your neighbor as yourself.")], props=TEMPLE, cam="push2", kw=["NEIGHBOR"]),
 sc(("NOT FAR", "FROM GOD"), "temple", ["Pharisee 120 f t0:bow", "Jesus 60 t0:talk"],
    "The teacher agreed. And Jesus told him: you are not far from the kingdom of God.", props=TEMPLE, cam="pull", kw=["KINGDOM"]),
])
S("theway", "John 14", "The Way", "There is one way home to the Father, and it's Jesus. If you believe it,", [
 sc(("HOW DO WE", "KNOW THE WAY?"), "house", ["John 130 f t0:talk", "Jesus 60 t0:idle"],
    "On his last night, Jesus told the disciples he was going away. Thomas asked:", [("John", "Lord, we don't know where you are going. How can we know the way?")], props=[("table", 100)], cam="snap", kw=["WAY"]),
 sc(("I AM", "THE WAY"), "house", ["Jesus 90 t0:point_up", "John 145 f t0:look_up"],
    "Jesus answered:", [("Jesus", "I am the way, the truth, and the life.")], props=[("table", 100)], cam="push", kw=["WAY", "TRUTH", "LIFE"], flash=[0.3]),
 sc(("MANY", "ROOMS"), "golden", ["Jesus 90 t0:welcome", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "He said: in my Father's house are many rooms. I am going to prepare a place for you.", props=OLIVE, cam="push2", kw=["PLACE"]),
 sc(("I WILL", "COME BACK"), "golden", ["Jesus 90 t0:raise", "Peter 40 t0:pray", "John 145 f t0:pray"],
    "And I will come back, and take you to be with me.", props=OLIVE, cam="pull", kw=["BACK"]),
])
S("guards", "Matthew 28", "Risen", "Money can buy a lie, but it can't stop the truth. If you believe he's risen,", [
 sc(("PAID", "TO LIE"), "palace", ["Priest 60 t0:offer", "Soldier 130 f t0:look_up"],
    "The soldiers who guarded Jesus' tomb were handed a bag of money, and told to lie.", props=PAL, cam="snap", kw=["MONEY", "LIE"]),
 sc(("THE EARTH", "SHOOK"), "dawn", ["Soldier 50 t0:cower", "Angel 120 f y236 t0:raise"],
    "That morning, an angel rolled away the stone. The guards shook with fear, and fell down like dead men.", props=[("tomb", 120)], cam="push", kw=["ANGEL"], quake=(0.2, 1.5), flash=[0.2]),
 sc(("SAY THIS", "INSTEAD"), "palace", ["Priest 90 t0:point", "Soldier 145 f t0:bow"],
    "The leaders told them:", [("Priest", "Say his disciples came at night and stole the body.")], props=PAL, cam="push2", kw=["STOLE"]),
 sc(("BUT THE TOMB", "WAS EMPTY"), "dawn", ["Soldier 90 t0:shield_eyes"],
    "They took the money. But nothing could change the truth: Jesus was alive.", props=[("tomb", 120)], cam="pull", kw=["ALIVE"]),
], mood="tense")
S("race", "John 20", "Run", "Run to Jesus, and you will find he kept every promise. If you're running to him,", [
 sc(("THEY RAN", "TO THE TOMB"), "dawn", ["Peter 40 t0:flee w130@0-3", "John 80 t0:flee w160@0-2.5"],
    "Two disciples raced each other to Jesus' tomb as fast as they could run.", props=[("tomb", 130)], cam="snap", kw=["RACED"]),
 sc(("HE'S", "GONE!"), "dawn", ["Mary 90 t0:shout"],
    "Mary Magdalene had run to tell them:", [("Mary", "They have taken the Lord out of the tomb!")], props=TOWN, cam="push", kw=["TOMB"]),
 sc(("JOHN", "WON"), "dawn", ["John 70 t0:look_up", "Peter 30 t0:walk w110@0-2"],
    "John got there first and looked in. Peter rushed straight inside.", props=[("tomb", 130)], cam="push2", kw=["FIRST"]),
 sc(("THE CLOTHES", "WERE FOLDED"), "dawn", ["Peter 60 t0:shield_eyes", "John 120 f t0:raise"],
    "The burial cloths were lying there, neatly folded. John saw it, and he believed.", props=[("tomb", 130)], cam="pull", kw=["BELIEVED"]),
], mood="hope")
S("magdalene", "John 20", "Mary", "Jesus knows your name, and he calls you by it. If you hear him,", [
 sc(("HE SAID", "HER NAME"), "dawn", ["Mary 60 t0:hide_face t2.5:look_up", "Jesus 130 f t0:welcome"],
    "She was crying at the empty tomb. Then a man said one word, and everything changed:", [("Jesus", "Mary.")], props=[("tomb", 40), ("tree", 165)], cam="snap", kw=["WORD"]),
 sc(("WHERE IS", "HE?"), "dawn", ["Mary 90 t0:hide_face"],
    "Mary Magdalene thought someone had stolen Jesus' body. She stayed there, weeping.", props=[("tomb", 40)], cam="push", kw=["WEEPING"]),
 sc(("THE", "GARDENER?"), "dawn", ["Mary 60 t0:talk", "Jesus 130 f t0:idle"],
    "She thought he was the gardener, and begged:", [("Mary", "Sir, if you took him away, tell me where he is!")], props=[("tomb", 40), ("tree", 165)], cam="push2", kw=["GARDENER"]),
 sc(("TEACHER!", ""), "golden", ["Mary 70 t0:kneel", "Jesus 120 f t0:welcome"],
    "When he said her name, she knew him. She cried out:", [("Mary", "Teacher!")], props=[("tree", 165)], cam="pull", kw=["TEACHER"]),
], mood="hope")
S("anna", "Luke 2", "Amen", "God sees every prayer, even the ones you've prayed for years. If you're still praying,", [
 sc(("SHE PRAYED", "FOR 60 YEARS"), "temple", ["Woman 90 t0:pray"],
    "An old widow prayed in the temple, night and day, for over sixty years.", props=TEMPLE, cam="snap", kw=["SIXTY"]),
 sc(("ANNA", "THE PROPHET"), "temple", ["Woman 90 t0:kneel"],
    "Her name was Anna. Her husband died when she was young, and she gave her whole life to God.", props=TEMPLE, cam="push", kw=["WHOLE"]),
 sc(("THEN SHE", "SAW HIM"), "temple", ["Mary 120 f t0:carry", "Woman 60 t0:look_up t1.5:raise"],
    "One day, Mary and Joseph walked in with baby Jesus. Anna came up to them, and thanked God.", props=TEMPLE, cam="push2", kw=["JESUS"]),
 sc(("SHE TOLD", "EVERYONE"), "temple", ["Woman 70 t0:talk", "Elder 140 f t0:look_up"],
    "Then she told everyone who was waiting for God to save them:", [("Woman", "He is here!")], props=TEMPLE, cam="pull", kw=["HERE"]),
], mood="hope")
S("bethlehem", "Micah 5", "Amen", "God planned Christmas long before it happened. If you believe it,", [
 sc(("GOD NAMED", "THE TOWN"), "night", ["Elder 90 t0:point_up"],
    "Seven hundred years before Jesus was born, God named the exact town where it would happen.", props=TOWN, cam="snap", kw=["SEVEN", "HUNDRED"]),
 sc(("BETHLEHEM,", "SO SMALL"), "night", ["Elder 70 t0:talk"],
    "The prophet Micah wrote:", [("Elder", "Bethlehem, you are small, but out of you will come a ruler for Israel.")], props=TOWN, cam="push", kw=["BETHLEHEM"]),
 sc(("WHERE WILL", "HE BE BORN?"), "palace", ["King 120 f t0:shout", "Priest 60 t0:talk"],
    "Centuries later, King Herod asked the priests where the Messiah would be born. They answered:", [("Priest", "In Bethlehem.")], props=PAL, cam="push2", kw=["BETHLEHEM"]),
 sc(("EXACTLY", "THERE"), "night", ["Mary 70 t0:kneel", "Shepherd 130 f t0:kneel"],
    "And that is exactly where Jesus was born.", props=TOWN, cam="pull", kw=["EXACTLY"]),
], mood="hope")
S("isaiah9", "Isaiah 9", "Wonderful", "This Christmas, remember who Jesus really is. If you know him,", [
 sc(("5 NAMES", "FOR ONE BABY"), "night", ["Elder 90 t0:raise"],
    "Seven hundred years before Christmas, a prophet gave one baby five incredible names.", props=TOWN, cam="snap", kw=["FIVE"]),
 sc(("A CHILD", "IS BORN"), "night", ["Elder 90 t0:point_up"],
    "Isaiah wrote:", [("Elder", "For unto us a child is born, unto us a son is given.")], props=TOWN, cam="push", kw=["CHILD"]),
 sc(("WONDERFUL", "COUNSELOR"), "golden", ["Elder 90 t0:raise"],
    "", [("Elder", "He will be called Wonderful Counselor, Mighty God, Everlasting Father, Prince of Peace.")], props=TOWN, cam="push2", kw=["WONDERFUL", "MIGHTY"]),
 sc(("ALL OF THEM", "CAME TRUE"), "night", ["Mary 90 t0:kneel"],
    "Every name pointed to one baby, born in Bethlehem.", props=TOWN, cam="pull", kw=["BETHLEHEM"]),
], mood="hope")
# ============================ ACTS / PAUL ============================
S("basket", "Acts 9", "Escape", "When people block the door, God opens a window. If you believe it,", [
 sc(("PAUL ESCAPED", "IN A BASKET"), "night", ["Paul 90 y150 s1.5 t0:hands"],
    "Paul's friends lowered him over the city wall in a basket, in the middle of the night.", props=[("wall",)], cam="snap", kw=["BASKET"]),
 sc(("THEY WANTED", "HIM DEAD"), "night", ["Soldier 50 t0:point", "Villain 130 f t0:shout"],
    "His old friends now wanted to kill him. They watched the city gates day and night.", props=[("wall",)], cam="push", kw=["KILL"]),
 sc(("THROUGH THE", "WINDOW"), "night", ["Peter 60 t0:carry", "John 120 f t0:carry"],
    "So his new friends found an opening in the wall, and let him down slowly with ropes.", props=[("wall",)], cam="push2", kw=["ROPES"]),
 sc(("HE", "MADE IT"), "dawn", ["Paul 90 t0:walk w150@0-3"],
    "Paul got away safely, and went on to tell the whole world about Jesus.", cam="pull", kw=["WORLD"]),
])
S("ananiasbrave", "Acts 9", "Brave", "God may send you to the person you fear the most. If you would go,", [
 sc(("GO VISIT YOUR", "WORST ENEMY"), "house", ["Elder 90 t0:look_up"],
    "God told a man named Ananias to go and visit the most dangerous man in the city.", cam="snap", kw=["DANGEROUS"]),
 sc(("BUT LORD,", "HE KILLS US!"), "house", ["Elder 90 t0:hands"],
    "Ananias said:", [("Elder", "Lord, I've heard about this man. He came here to arrest your people!")], cam="push", kw=["ARREST"]),
 sc(("HE IS", "MY CHOSEN ONE"), "house", ["Elder 90 t0:kneel"],
    "But God said:", [("God", "Go. He is my chosen instrument.")], cam="push2", kw=["CHOSEN"], flash=[0.6]),
 sc(("BROTHER", "SAUL"), "house", ["Elder 60 t0:welcome", "Paul 130 f t0:kneel t2.5:look_up"],
    "Ananias went, put his hands on him, and said: | Something like scales fell from Saul's eyes, and he could see.", [("Elder", "Brother Saul, Jesus sent me.")], cam="pull", kw=["BROTHER", "SEE"]),
])
S("split", "Acts 15", "Restore", "Even broken friendships can be healed. If you have someone to forgive,", [
 sc(("BEST FRIENDS", "SPLIT UP"), "day", ["Paul 50 t0:point", "Elder 140 f t0:cross_arms"],
    "Paul and Barnabas had faced everything together. Then they had a fight so bad, they went separate ways.", props=TOWN, cam="snap", kw=["SEPARATE"]),
 sc(("THE YOUNG", "MAN WHO QUIT"), "day", ["Boy 90 t0:walk w160@0-3"],
    "It was about John Mark, a young helper who had quit and gone home on their first trip.", props=TOWN, cam="push", kw=["QUIT"]),
 sc(("NO", "SECOND CHANCE"), "day", ["Paul 50 t0:talk", "Elder 140 f t0:welcome"],
    "Paul refused to take him again. Barnabas wanted to give him another chance.", props=TOWN, cam="push2", kw=["CHANCE"]),
 sc(("YEARS", "LATER..."), "prison", ["Paul 90 t0:talk"],
    "Years later, in prison, Paul wrote: | God had healed it all.", [("Paul", "Bring Mark with you. He is very useful to me.")], cam="pull", kw=["USEFUL"]),
])
S("riot", "Acts 19", "Jesus", "When Jesus changes lives, the whole world notices. If he changed yours,", [
 sc(("A WHOLE CITY", "RIOTED"), "day", ["Villain 50 t0:shout", "Fisherman 100 t0:shout", "Woman 145 f t0:shout"],
    "A whole city filled the stadium, screaming for two hours straight, all because of Paul.", props=[("statue", 90)], cam="snap", kw=["HOURS"], quake=(0.3, 1.2)),
 sc(("NO MORE", "IDOLS"), "day", ["Villain 90 t0:point"],
    "So many people followed Jesus that the silversmiths stopped selling idols. One of them shouted:", [("Villain", "This man is ruining our business!")], props=[("statue", 150)], cam="push", kw=["IDOLS"]),
 sc(("GREAT IS", "ARTEMIS!"), "day", ["Fisherman 50 t0:cheer", "Villain 130 f t0:cheer"],
    "The crowd chanted the name of their goddess, over and over:", [("Crowd", "Great is Artemis of the Ephesians!")], props=[("statue", 90)], cam="push2", kw=["ARTEMIS"]),
 sc(("CALM", "DOWN"), "day", ["Elder 90 t0:raise"],
    "Finally the city clerk calmed them down and sent everyone home. And the church kept growing.", props=[("statue", 150)], cam="pull", kw=["GROWING"]),
], mood="tense")
S("farewell", "Acts 20", "Love", "Real love cries when it says goodbye. If someone like that is in your life,", [
 sc(("THEY CRIED", "AND HUGGED HIM"), "shore", ["Paul 70 t0:hug", "Elder 110 f t0:hug", "Fisherman 150 f t0:hide_face"],
    "Grown men were crying on the beach, hugging Paul and kissing him goodbye.", props=[("boat", 140)], cam="snap", kw=["CRYING"]),
 sc(("YOU WON'T", "SEE ME AGAIN"), "shore", ["Paul 90 t0:talk"],
    "Paul told the church leaders:", [("Paul", "None of you will ever see my face again.")], props=[("boat", 150)], cam="push", kw=["AGAIN"]),
 sc(("THEY PRAYED", "TOGETHER"), "shore", ["Paul 60 t0:kneel", "Elder 120 f t0:kneel"],
    "He knelt down with all of them on the sand, and prayed.", props=[("boat", 150)], cam="push2", kw=["PRAYED"]),
 sc(("TO THE", "SHIP"), "shore", ["Paul 80 t0:walk w150@0-3", "Elder 40 t0:hide_face"],
    "Then they walked him all the way to the ship, and stood on the beach watching, until he was gone. They loved him that much.", props=[("boat", 150)], cam="pull", kw=["LOVED"]),
])
S("allthings", "Philippians 4", "Strength", "Christ gives you strength for whatever you're facing. If you need it today,", [
 sc(("WRITTEN FROM", "PRISON"), "prison", ["Paul 90 t0:talk"],
    "The most famous verse about strength was written by a man in chains.", cam="snap", kw=["CHAINS"]),
 sc(("HUNGRY.", "BEATEN. ALONE."), "prison", ["Paul 90 t0:pray"],
    "Paul had been beaten, shipwrecked, hungry, and thrown in prison. And he wrote:", [("Paul", "I have learned to be content, whatever happens.")], cam="push", kw=["CONTENT"]),
 sc(("THE", "SECRET"), "prison", ["Paul 90 t0:point_up"],
    "Then he shared his secret:", [("Paul", "I can do all things through Christ, who gives me strength.")], cam="push2", kw=["STRENGTH"], flash=[1.0]),
 sc(("NOT ABOUT", "WINNING"), "prison", ["Paul 90 t0:hands"],
    "It's not a promise to win every game. It's strength to stay faithful, no matter what.", cam="pull", kw=["FAITHFUL"]),
])
# ============================ OLD TESTAMENT ============================
S("mosesflees", "Exodus 2", "Purpose", "God can use your worst mistake to start your greatest purpose. If you believe it,", [
 sc(("MOSES", "WAS WANTED"), "desert", ["Moses 90 t0:flee w160@0-3"],
    "The prince of Egypt ran for his life into the desert. Pharaoh wanted him dead.", props=PALMS, cam="snap", kw=["DEAD"]),
 sc(("HE", "SNAPPED"), "day", ["Moses 70 t0:strike", "Soldier 130 f t0:cower"],
    "Moses saw an Egyptian beating one of his Hebrew people, and he killed the Egyptian.", props=TOWN, cam="push", kw=["KILLED"]),
 sc(("WHO MADE", "YOU JUDGE?"), "day", ["Fisherman 120 f t0:point", "Moses 60 t0:hide_face"],
    "The next day, a Hebrew man said to him:", [("Fisherman", "Who made you ruler over us? Will you kill me too?")], props=TOWN, cam="push2", kw=["RULER"]),
 sc(("40 YEARS", "IN THE DESERT"), "desert", ["Moses 70 t0:idle", "Shepherd 130 f t0:idle", "sheep 100"],
    "Moses hid in Midian as a shepherd for forty years. But God was preparing him to lead a nation.", props=[("well", 150)], cam="pull", kw=["FORTY"]),
], mood="tense")
S("marah", "Exodus 15", "Sweet", "God can turn your bitter moments sweet. If you trust him,", [
 sc(("THE WATER", "WAS BITTER"), "desert", ["Fisherman 60 t0:eat t1.5:hide_face", "Woman 130 f t0:look_up"],
    "Three days without water. Then they finally found some, and it was too bitter to drink.", props=[("well", 150)], cam="snap", kw=["BITTER"]),
 sc(("WHAT WILL", "WE DRINK?"), "desert", ["Woman 60 t0:shout", "Moses 130 f t0:idle"],
    "The people turned against Moses:", [("Woman", "What are we supposed to drink?")], props=PALMS, cam="push", kw=["DRINK"]),
 sc(("HE CRIED", "TO GOD"), "desert", ["Moses 90 t0:pray"],
    "Moses cried out to the Lord, and God showed him a piece of wood.", props=[("tree", 140)], cam="push2", kw=["WOOD"]),
 sc(("SWEET", "WATER"), "golden", ["Moses 70 t0:raise", "Woman 130 f t0:cheer", "Boy 160 f t0:cheer"],
    "Moses threw it into the water, and the water became sweet. Everyone drank until they were full.", props=[("well", 30)], cam="pull", kw=["SWEET"], flash=[0.6]),
], mood="hope")
S("gibeon", "Joshua 9", "Pray", "Before every big decision, ask God first. If you will,", [
 sc(("TRICKED WITH", "MOLDY BREAD"), "day", ["Fisherman 60 t0:offer", "Soldier 130 f t0:look_up"],
    "Strangers walked into Joshua's camp with moldy bread and worn out sandals. It was all a trick.", props=TENTS, cam="snap", kw=["TRICK"]),
 sc(("WE CAME", "FROM FAR AWAY"), "day", ["Fisherman 60 t0:talk", "Soldier 130 f t0:idle"],
    "They lied:", [("Fisherman", "We came from a far country. Look how old our bread is!")], props=TENTS, cam="push", kw=["FAR"]),
 sc(("THEY DIDN'T", "ASK GOD"), "day", ["Soldier 90 t0:offer", "Fisherman 140 f t0:bow"],
    "Joshua's leaders looked at the bread, but they did not ask the Lord. They made a peace treaty.", props=TENTS, cam="push2", kw=["ASK"]),
 sc(("THEY LIVED", "NEXT DOOR"), "dusk", ["Soldier 70 t0:hide_face"],
    "Three days later, they found out the Gibeonites lived right next door.", props=TOWN, cam="pull", kw=["NEXT"]),
])
S("whoami", "2 Samuel 7", "Grace", "God's promises are bigger than your past. If you believe it,", [
 sc(("WHO AM I,", "LORD?"), "palace", ["David 90 t0:kneel"],
    "The most powerful king in Israel sat down before God and asked:", [("David", "Who am I, Lord, that you have brought me this far?")], props=PAL, cam="snap", kw=["WHO"]),
 sc(("JUST A", "SHEPHERD BOY"), "day", ["David 90 s1.4 t0:idle", "sheep 50"],
    "David remembered where he came from. A shepherd boy, taking care of sheep in the fields.", cam="push", kw=["SHEPHERD"]),
 sc(("A FOREVER", "PROMISE"), "night", ["Elder 90 t0:point_up"],
    "God had told him through the prophet Nathan: your kingdom will last forever.", props=TOWN, cam="push2", kw=["FOREVER"]),
 sc(("IT POINTED", "TO JESUS"), "golden", ["David 90 t0:praise"],
    "That promise came true in Jesus, born in David's family, the King who reigns forever.", props=PAL, cam="pull", kw=["JESUS"]),
], mood="hope")
S("solomondream", "1 Kings 3", "Wisdom", "Ask God for wisdom, and he will give it generously. If you need it,", [
 sc(("ASK FOR", "ANYTHING"), "night", ["Solomon 90 t0:pray"],
    "God appeared to King Solomon in a dream, and said:", [("God", "Ask for whatever you want me to give you.")], props=PAL, cam="snap", kw=["WHATEVER"], flash=[0.3]),
 sc(("NOT MONEY.", "NOT POWER."), "night", ["Solomon 90 t0:kneel"],
    "He could have asked for gold, a long life, or the death of his enemies. Instead he said:", [("Solomon", "Give your servant a wise heart, to lead your people well.")], props=PAL, cam="push", kw=["WISE"]),
 sc(("GOD WAS", "PLEASED"), "night", ["Solomon 90 t0:look_up"],
    "God was so pleased that he said: | Because you asked for wisdom, I will also give you riches and honor.", [("God", "I will give you a wise heart, like no one before you.")], props=PAL, cam="push2", kw=["WISE"]),
 sc(("THE WISEST", "KING EVER"), "palace", ["Solomon 90 t0:raise", "Priest 40 t0:bow"],
    "Solomon became the wisest king in the world.", props=PAL, cam="pull", kw=["WISEST"]),
])
S("smallcloud", "1 Kings 18", "Pray", "Don't stop praying. Small answers can turn into a flood. If you're still praying,", [
 sc(("A CLOUD THE SIZE", "OF A HAND"), "day", ["Boy 120 f t0:point_up", "Elder 60 t0:pray"],
    "After seven prayers, the servant finally saw it: a tiny cloud, the size of a man's hand.", props=[("palm", 160)], cam="snap", kw=["SEVEN"]),
 sc(("3 YEARS", "WITHOUT RAIN"), "desert", ["Fisherman 90 t0:hide_face"],
    "There had been no rain for three and a half years. Everything was dying.", props=[("palm", 30)], cam="push", kw=["THREE"]),
 sc(("NOTHING.", "AGAIN."), "day", ["Elder 60 t0:kneel", "Boy 120 f t0:talk"],
    "Elijah prayed and sent his servant to look at the sea. Six times he came back:", [("Boy", "There is nothing there.")], props=[("palm", 160)], cam="push2", kw=["NOTHING"]),
 sc(("THEN THE", "RAIN CAME"), "storm", ["Elder 70 t0:raise", "Boy 130 f t0:cheer"],
    "But Elijah kept praying. And the sky turned black, and a huge storm poured down.", cam="pull", kw=["RAIN"], quake=(0.4, 1.0)),
], mood="hope")
S("hundredmen", "2 Kings 4", "Enough", "In God's hands, a little is more than enough. If you believe it,", [
 sc(("20 LOAVES,", "100 MEN"), "day", ["Elder 70 t0:offer", "Fisherman 130 f t0:look_up"],
    "Twenty small loaves of bread. A hundred hungry men. Everyone said it was impossible.", props=TOWN, cam="snap", kw=["IMPOSSIBLE"]),
 sc(("A SMALL", "GIFT"), "day", ["Fisherman 60 t0:carry", "Elder 130 f t0:welcome"],
    "During a famine, a man brought the prophet Elisha the first bread from his harvest.", props=TOWN, cam="push", kw=["FAMINE"]),
 sc(("HOW CAN", "THIS FEED THEM?"), "day", ["Fisherman 60 t0:talk", "Elder 130 f t0:point"],
    "Elisha said: give it to the people. His servant asked: | Elisha said:", [("Fisherman", "How can I set this before a hundred men?"), ("Elder", "The Lord says: they will eat, and have some left over.")], props=TOWN, cam="push2", kw=["HUNDRED"]),
 sc(("THERE WAS", "LEFTOVERS"), "golden", ["Fisherman 50 t0:eat", "Boy 100 t0:eat", "Elder 145 f t0:praise"],
    "They all ate, and there was food left over, just as God said.", props=TOWN, cam="pull", kw=["LEFT"]),
], mood="hope")
S("fourlepers", "2 Kings 7", "Share", "When God blesses you, share the good news. If you will,", [
 sc(("AN EMPTY", "ARMY CAMP"), "dusk", ["Fisherman 60 t0:look_up", "Elder 120 f t0:look_up"],
    "Four starving men walked into an enemy army camp. It was completely empty.", props=TENTS, cam="snap", kw=["EMPTY"]),
 sc(("WHY SIT HERE", "AND DIE?"), "night", ["Fisherman 90 t0:talk", "Elder 40 t0:hide_face"],
    "They had leprosy, and the city was starving under siege. They said:", [("Fisherman", "Why sit here until we die? Let's go to the enemy camp.")], props=[("wall",)], cam="push", kw=["DIE"]),
 sc(("GOD SCARED", "THE ARMY"), "night", ["Soldier 60 t0:flee w-40@0-2", "Soldier 130 t0:flee w-20@0.3-2.3"],
    "God had made the enemy hear the sound of a great army. They ran away, leaving everything behind.", props=TENTS, cam="push2", kw=["RAN"], quake=(0.3, 1.2)),
 sc(("THIS IS", "GOOD NEWS!"), "dusk", ["Fisherman 60 t0:eat", "Elder 120 f t0:point"],
    "They ate and drank, and then said: | They ran back and saved the whole city.", [("Elder", "This is a day of good news. We can't keep it to ourselves!")], props=TENTS, cam="pull", kw=["NEWS"]),
], mood="tense")
S("manasseh", "2 Chronicles 33", "Mercy", "No one is too far gone for God's mercy. If you believe it,", [
 sc(("THE WORST", "KING EVER"), "palace", ["King 90 t0:laugh"],
    "He was the most evil king Judah ever had. He even sacrificed his own sons to idols.", props=PAL, cam="snap", kw=["EVIL"], mood="tense"),
 sc(("DRAGGED AWAY", "IN CHAINS"), "dusk", ["Soldier 50 t0:point", "King 120 f t0:cower"],
    "God warned him again and again. He would not listen. So the Assyrians dragged him away with hooks and chains.", cam="push", kw=["CHAINS"]),
 sc(("THEN", "HE PRAYED"), "prison", ["King 90 t0:kneel"],
    "In prison, Manasseh humbled himself, and cried out to God:", [("King", "Lord, forgive me.")], cam="push2", kw=["FORGIVE"]),
 sc(("GOD", "LISTENED"), "palace", ["King 90 t0:praise"],
    "God heard him, and brought him back to Jerusalem. Then Manasseh knew that the Lord is God.", props=PAL, cam="pull", kw=["HEARD"]),
], mood="tense")
S("jonahplant", "Jonah 4", "Mercy", "God's mercy is bigger than our anger. If you're thankful for it,", [
 sc(("JONAH WAS", "FURIOUS"), "desert", ["Elder 90 t0:shout"],
    "God forgave a whole city, and his prophet was furious about it.", props=[("town",)], cam="snap", kw=["FURIOUS"]),
 sc(("I KNEW", "IT!"), "desert", ["Elder 90 t0:talk"],
    "Jonah said:", [("Elder", "I knew you were merciful! That's why I ran away!")], cam="push", kw=["MERCIFUL"]),
 sc(("A PLANT", "AND A WORM"), "day", ["Elder 70 t0:welcome t3.2:shout"],
    "God made a plant grow to shade him. Jonah loved it. The next day, a worm killed it, and Jonah was angry again.", props=[("tree", 120)], cam="push2", kw=["WORM"]),
 sc(("SHOULD I NOT", "CARE?"), "golden", ["Elder 90 t0:look_up"],
    "God said:", [("God", "You cared about a plant. Should I not care about a city of people?")], props=[("town",)], cam="pull", kw=["CARE"]),
])
S("abramcall", "Genesis 12", "Faith", "Faith means following God before you see the whole map. If you will follow,", [
 sc(("LEAVE", "EVERYTHING"), "dawn", ["Elder 90 t0:look_up"],
    "God told a 75 year old man to leave his home, his family, and his country.", props=TOWN, cam="snap", kw=["LEAVE"]),
 sc(("GO TO", "A LAND I'LL SHOW YOU"), "night", ["Elder 90 t0:kneel"],
    "God said:", [("God", "Go to the land I will show you. I will make you a great nation.")], cam="push", kw=["GREAT"], flash=[0.4]),
 sc(("HE DIDN'T", "KNOW WHERE"), "desert", ["Elder 50 t0:walk w150@0-4", "Woman 20 t0:walk w115@0-4"],
    "Abram didn't know where he was going. But he packed up and went.", props=PALMS, cam="push2", kw=["WENT"]),
 sc(("FATHER OF", "MANY NATIONS"), "night", ["Elder 90 t0:raise"],
    "And through him, God blessed every nation on earth.", cam="pull", kw=["EVERY"]),
], mood="hope")
S("cliff", "1 Samuel 14", "Faith", "With God, it doesn't matter how many are against you. If you believe it,", [
 sc(("2 MEN VS", "AN ARMY"), "day", ["Soldier 60 t0:strike", "Boy 120 f s1.75 t0:strike"],
    "Two young men climbed a cliff on their hands and knees, to attack an entire army.", cam="snap", kw=["ARMY"], quake=(1.5, 2.2)),
 sc(("NOTHING CAN", "STOP GOD"), "day", ["Soldier 60 t0:talk", "Boy 120 f s1.75 t0:look_up"],
    "Prince Jonathan told his armor bearer:", [("Soldier", "Nothing can stop the Lord from saving, by many or by few.")], cam="push", kw=["NOTHING"]),
 sc(("I'M WITH", "YOU"), "day", ["Boy 90 s1.75 t0:raise"],
    "His armor bearer answered:", [("Boy", "Do what you want. I am with you, heart and soul.")], cam="push2", kw=["HEART"]),
 sc(("THE GROUND", "SHOOK"), "dusk", ["Soldier 60 t0:cheer", "Boy 120 f s1.75 t0:cheer"],
    "They climbed up, and God shook the ground. The enemy panicked, and Israel won.", cam="pull", kw=["SHOOK"], quake=(0.3, 1.5)),
], mood="tense")
S("judah", "Genesis 44", "Love", "Love takes the place of someone else. That's what Jesus did for you. If you believe it,", [
 sc(("TAKE ME", "INSTEAD"), "palace", ["Fisherman 90 t0:kneel"],
    "A man fell on his knees before the ruler of Egypt, and begged to become a slave in his brother's place.", props=PAL, cam="snap", kw=["SLAVE"]),
 sc(("THE CUP", "WAS FOUND"), "palace", ["Soldier 60 t0:point", "Boy 130 f t0:hide_face"],
    "A silver cup was found in young Benjamin's bag. Now he would be a slave forever.", props=PAL, cam="push", kw=["SILVER"]),
 sc(("JUDAH", "STEPPED UP"), "palace", ["Fisherman 60 t0:talk", "King 130 f t0:idle"],
    "Judah, the brother who once sold Joseph, now said: | He didn't know the ruler was Joseph.", [("Fisherman", "Let me stay as your slave instead. Let the boy go home to our father.")], props=PAL, cam="push2", kw=["INSTEAD"]),
 sc(("I AM", "JOSEPH!"), "palace", ["King 70 t0:hide_face t2:welcome", "Fisherman 130 f t0:look_up"],
    "Joseph couldn't hold it in anymore. He cried so loud that all of Egypt heard him.", props=PAL, cam="pull", kw=["JOSEPH"]),
])

# ---- replacements (Dec 7 review: avoid any overlap with already-posted videos)
for _k in ("jesuskids", "ananiasbrave", "race", "smallcloud", "judah"): STORIES.pop(_k, None)
S("nicodemus2", "John 19", "Courage", "It's never too late to stand up for Jesus. If you're standing with him,", [
 sc(("THE SECRET FOLLOWER", "STOOD UP"), "dusk", ["Pharisee 90 t0:carry w120@0.3-3"],
    "A powerful leader walked out in public carrying 75 pounds of spices, for the body of Jesus.", props=[("cross", 150)], cam="snap", kw=["SEVENTY", "PUBLIC"]),
 sc(("HE CAME", "AT NIGHT"), "night", ["Pharisee 60 t0:talk", "Jesus 130 f t0:idle"],
    "Years before, Nicodemus had visited Jesus secretly, at night. He was afraid of what people would say.", props=TOWN, cam="push", kw=["SECRETLY"]),
 sc(("EVERYONE", "RAN AWAY"), "storm", ["Pharisee 90 t0:hide_face"],
    "Now Jesus was dead, and almost all of his followers had run away.", props=[("crosses",)], cam="push2", kw=["RUN"]),
 sc(("NOT A SECRET", "ANYMORE"), "golden", ["Pharisee 60 t0:carry", "Elder 130 f t0:carry"],
    "But Nicodemus and Joseph of Arimathea stepped out, and gave Jesus a burial fit for a king.", props=[("tomb", 140)], cam="pull", kw=["KING"]),
])
S("micaiah", "1 Kings 22", "Truth", "Tell the truth, even when you're the only one. If you would,", [
 sc(("400 PROPHETS", "VS ONE"), "palace", ["Elder 90 t0:idle", "Priest 40 t0:cheer", "Pharisee 145 f t0:cheer"],
    "Four hundred prophets told the king what he wanted to hear. One man refused.", props=PAL, cam="snap", kw=["FOUR", "HUNDRED"]),
 sc(("YOU WILL", "WIN!"), "palace", ["Priest 60 t0:raise", "King 130 f t0:laugh"],
    "King Ahab wanted to go to war. All his prophets shouted:", [("Priest", "Attack! The Lord will give you victory!")], props=PAL, cam="push", kw=["VICTORY"]),
 sc(("I ONLY SAY", "WHAT GOD SAYS"), "palace", ["Elder 70 t0:point_up", "King 140 f t0:cross_arms"],
    "Then the prophet Micaiah was brought in. They told him to agree. He said:", [("Elder", "I will only say what the Lord tells me.")], props=PAL, cam="push2", kw=["ONLY"]),
 sc(("THE TRUTH", "CAME TRUE"), "dusk", ["Soldier 90 t0:cower"],
    "He warned that the king would die in battle. They threw him in prison. But that is exactly what happened.", cam="pull", kw=["EXACTLY"], quake=(0.4, 1.0)),
], mood="tense")
S("barnabas", "Acts 9", "Encourage", "Be the person who believes in someone when no one else will. If you will,", [
 sc(("EVERYONE WAS", "AFRAID OF HIM"), "day", ["Paul 90 t0:idle", "Peter 30 t0:cower", "John 150 f t0:hide_face"],
    "Saul came to Jerusalem to join the disciples. But they were all terrified of him.", props=TOWN, cam="snap", kw=["TERRIFIED"]),
 sc(("HE USED TO", "HUNT THEM"), "dusk", ["Paul 90 t0:point"],
    "Before he met Jesus, Saul had arrested and hurt the followers of Jesus.", props=TOWN, cam="push", kw=["ARRESTED"]),
 sc(("EXCEPT", "ONE MAN"), "day", ["Elder 60 t0:welcome", "Paul 120 f t0:look_up"],
    "Then Barnabas took Saul by the hand, brought him to the apostles, and said:", [("Elder", "He met the Lord. He has preached boldly in Jesus' name.")], props=TOWN, cam="push2", kw=["BOLDLY"]),
 sc(("SON OF", "ENCOURAGEMENT"), "golden", ["Paul 60 t0:cheer", "Peter 120 f t0:welcome", "Elder 160 f t0:praise"],
    "Barnabas means son of encouragement. Because one man believed in him, Saul became the apostle Paul.", props=TOWN, cam="pull", kw=["PAUL"]),
])
S("fish", "Luke 24", "Alive", "Jesus really rose from the dead. Not a ghost. Alive! If you believe it,", [
 sc(("A GHOST?!", ""), "house", ["Jesus 90 t0:welcome", "Peter 40 t0:cower", "John 145 f t0:cower"],
    "The disciples were hiding in a locked room, when Jesus suddenly stood among them.", props=[("table", 140)], cam="snap", kw=["SUDDENLY"], flash=[0.2]),
 sc(("TOUCH", "AND SEE"), "house", ["Jesus 90 t0:hands", "Peter 40 t0:look_up"],
    "They thought they were seeing a ghost. Jesus said:", [("Jesus", "Touch me and see. A ghost does not have flesh and bones.")], props=[("table", 140)], cam="push", kw=["GHOST"]),
 sc(("HE ATE", "A FISH"), "house", ["Jesus 90 t0:eat", "John 145 f t0:offer"],
    "Then he asked:", [("Jesus", "Do you have anything here to eat?")], props=[("table", 140)], cam="push2", kw=["EAT"]),
 sc(("HE IS", "REALLY ALIVE!"), "house", ["Jesus 90 t0:eat", "Peter 40 t0:cheer", "John 145 f t0:cheer"],
    "They gave him a piece of fish, and he ate it right in front of them.", props=[("table", 140)], cam="pull", kw=["FISH"]),
], mood="hope")
S("esauhug", "Genesis 33", "Forgive", "Forgiveness can heal what years of anger broke. If you need to forgive someone,", [
 sc(("HE RAN", "TO HUG HIM"), "golden", ["Fisherman 60 t0:hug", "Shepherd 105 f t0:hug"],
    "Twenty years of hatred ended in one moment. Esau ran to his brother, and hugged him.", props=TENTS, cam="snap", kw=["TWENTY"]),
 sc(("HE WANTED", "HIM DEAD"), "dusk", ["Fisherman 90 t0:shout"],
    "Jacob had stolen his brother's blessing. Esau swore he would kill him.", props=TENTS, cam="push", kw=["KILL"]),
 sc(("400 MEN", "WERE COMING"), "dusk", ["Shepherd 90 t0:pray"],
    "Now Esau was coming with four hundred men. Jacob was terrified. He prayed, and bowed to the ground seven times.", props=TENTS, cam="push2", kw=["FOUR", "HUNDRED"]),
 sc(("THEY", "WEPT"), "golden", ["Fisherman 60 t0:hug", "Shepherd 105 f t0:hug"],
    "But Esau threw his arms around him, and they both cried. Jacob said: | God had changed both of their hearts.", [("Shepherd", "Seeing your face is like seeing the face of God.")], props=TENTS, cam="pull", kw=["CRIED"]),
])
