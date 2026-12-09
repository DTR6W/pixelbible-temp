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

# ============================ WEEK DEC 14-19 ============================
S("shepherds", "Luke 2", "Glory", "The good news came first to ordinary people. It's for you too. If you believe it,", [
 sc(("THE SKY", "EXPLODED WITH ANGELS"), "night", ["Shepherd 50 t0:cower", "Angel 120 f y236 t0:raise", "sheep 150"],
    "Poor shepherds were watching their sheep at night, when the sky suddenly filled with angels.", props=[("tree", 165)], cam="snap", kw=["ANGELS"], flash=[0.2]),
 sc(("DO NOT", "BE AFRAID"), "night", ["Angel 90 y236 t0:raise", "Shepherd 40 t0:shield_eyes"],
    "The angel said:", [("Angel", "Do not be afraid. Today a Savior has been born to you. He is Christ the Lord.")], cam="push", kw=["SAVIOR"]),
 sc(("GLORY", "TO GOD!"), "night", ["Angel 50 y236 t0:praise", "Angel 130 f y236 t0:praise", "Shepherd 90 t0:kneel"],
    "Then a whole army of angels appeared, singing:", [("Angel", "Glory to God in the highest, and peace on earth!")], cam="push2", kw=["GLORY", "PEACE"], flash=[0.4]),
 sc(("THEY", "RAN TO SEE HIM"), "night", ["Shepherd 60 t0:kneel", "Mary 120 f t0:kneel"],
    "The shepherds ran to Bethlehem, and found baby Jesus, lying in a manger, just like the angel said.", props=TOWN, cam="pull", kw=["JESUS"]),
], mood="hope")
S("wordflesh", "John 1", "Jesus", "God didn't stay far away. He came close, to you. If you believe it,", [
 sc(("GOD BECAME", "A BABY"), "night", ["Mary 90 t0:carry"],
    "The God who made the stars became a tiny baby, who needed his mother to hold him.", props=TOWN, cam="snap", kw=["BABY"]),
 sc(("IN THE", "BEGINNING"), "dawn", ["Elder 90 t0:point_up"],
    "John wrote:", [("Elder", "In the beginning was the Word, and the Word was with God, and the Word was God.")], cam="push", kw=["WORD", "GOD"]),
 sc(("HE MOVED", "INTO OUR WORLD"), "golden", ["Jesus 90 t0:welcome", "Boy 40 t0:look_up", "Woman 145 f t0:look_up"],
    "Then he wrote the most amazing sentence:", [("Elder", "The Word became flesh, and lived among us.")], props=TOWN, cam="push2", kw=["FLESH"]),
 sc(("FULL OF", "GRACE AND TRUTH"), "golden", ["Jesus 90 t0:raise", "Woman 40 t0:pray", "Fisherman 145 f t0:pray"],
    "That's Christmas. God came close enough to touch, full of grace and truth.", props=TOWN, cam="pull", kw=["GRACE", "TRUTH"]),
], mood="hope")
S("lamb", "John 1", "Lamb", "Jesus is the Lamb who takes away your sin. If you believe it,", [
 sc(("LOOK!", "THE LAMB OF GOD!"), "day", ["Fisherman 50 t0:point", "Jesus 140 f t0:walk"],
    "John the Baptist suddenly pointed at a man walking by, and shouted:", [("Fisherman", "Look! The Lamb of God, who takes away the sin of the world!")], props=[("palm", 20)], cam="snap", kw=["LAMB"]),
 sc(("WHY A", "LAMB?"), "dusk", ["Priest 90 t0:hands", "sheep 140"],
    "For centuries, people brought lambs to the temple, to be sacrificed for their sins.", props=[("altar", 40)], cam="push", kw=["SINS"]),
 sc(("THE LAST", "SACRIFICE"), "storm", ["Mary 50 t0:hide_face", "John 140 f t0:look_up"],
    "But Jesus would be the final lamb. He would die once, for everyone.", props=[("cross", 95)], cam="push2", kw=["EVERYONE"]),
 sc(("THEY", "FOLLOWED HIM"), "golden", ["Jesus 60 t0:welcome", "Peter 120 f t0:walk", "John 150 f t0:walk"],
    "Two of John's disciples heard it, and they started following Jesus that same day.", props=[("palm", 20)], cam="pull", kw=["FOLLOWING"]),
])
S("increase", "John 3", "Jesus", "It's not about being famous. It's about Jesus. If you agree,", [
 sc(("EVERYONE IS", "LEAVING YOU!"), "day", ["Fisherman 120 f t0:look_up", "John 40 t0:point", "Peter 80 t0:talk"],
    "John the Baptist's followers were upset. They told him:", [("Peter", "Teacher, everyone is going to Jesus now, instead of you!")], props=[("palm", 160)], cam="snap", kw=["EVERYONE"]),
 sc(("HE WAS", "FAMOUS"), "day", ["Fisherman 90 t0:raise", "Woman 40 t0:cheer", "Boy 145 f t0:cheer"],
    "John had been the most famous preacher in Israel. Crowds came from everywhere to hear him.", props=[("palm", 20)], cam="push", kw=["FAMOUS"]),
 sc(("HE MUST", "BECOME GREATER"), "golden", ["Fisherman 90 t0:point_up"],
    "But John wasn't jealous at all. He said:", [("Fisherman", "He must become greater, and I must become less.")], props=[("palm", 20)], cam="push2", kw=["GREATER"]),
 sc(("HIS JOY", "WAS FULL"), "golden", ["Fisherman 60 t0:praise", "Jesus 130 f t0:welcome"],
    "He said he was like the best friend at a wedding, just happy to see the groom. His joy was complete.", props=[("palm", 20)], cam="pull", kw=["JOY"]),
])
S("lostcoin", "Luke 15", "Found", "You are worth searching for. Heaven celebrates over you. If you believe it,", [
 sc(("SHE TORE THE", "HOUSE APART"), "house", ["Woman 90 t0:dig"],
    "A woman turned her whole house upside down, searching every corner, for one little coin.", cam="snap", kw=["ONE"]),
 sc(("1 OF", "10 COINS"), "house", ["Woman 90 t0:hide_face"],
    "She had ten silver coins, and one was missing. To her, it was precious.", cam="push", kw=["PRECIOUS"]),
 sc(("I FOUND", "IT!"), "house", ["Woman 60 t0:raise", "Girl 120 f t0:cheer", "Woman 150 f t0:cheer"],
    "When she found it, she called all her friends:", [("Woman", "Celebrate with me! I found my lost coin!")], cam="push2", kw=["FOUND"]),
 sc(("HEAVEN", "CELEBRATES"), "golden", ["Jesus 90 t0:point_up", "Fisherman 40 t0:look_up"],
    "Jesus said: in the same way, the angels of God celebrate over one person who comes back to him.", props=OLIVE, cam="pull", kw=["CELEBRATE"]),
], mood="hope")
S("midnight", "Luke 11", "Ask", "Keep asking, keep seeking, keep knocking. God will answer. If you believe it,", [
 sc(("KNOCKING", "AT MIDNIGHT"), "night", ["Fisherman 60 t0:strike"],
    "A man was banging on his friend's door in the middle of the night.", props=TOWN, cam="snap", kw=["MIDNIGHT"], quake=(0.3, 1.0)),
 sc(("LEND ME", "3 LOAVES!"), "night", ["Fisherman 70 t0:shout"],
    "He shouted:", [("Fisherman", "Friend, lend me three loaves of bread! A guest just arrived, and I have nothing!")], props=TOWN, cam="push", kw=["BREAD"]),
 sc(("GO AWAY,", "I'M SLEEPING!"), "house", ["Elder 90 t0:cross_arms"],
    "His friend yelled back:", [("Elder", "Don't bother me! The door is locked, and my kids are asleep!")], cam="push2", kw=["LOCKED"]),
 sc(("ASK, SEEK,", "KNOCK"), "golden", ["Jesus 90 t0:point_up", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "But because he kept knocking, his friend got up. Jesus said: ask, and it will be given. Seek, and you will find.", props=OLIVE, cam="pull", kw=["ASK", "SEEK"]),
])
S("saltlight", "Matthew 5", "Light", "You are the light of the world. Let it shine. If you will,", [
 sc(("YOU ARE THE", "LIGHT OF THE WORLD"), "night", ["Jesus 90 t0:point", "Fisherman 40 t0:look_up", "Woman 145 f t0:look_up"],
    "Jesus looked at a crowd of poor fishermen and farmers, and said something huge:", [("Jesus", "You are the light of the world.")], props=TOWN, cam="snap", kw=["LIGHT"]),
 sc(("THE SALT", "OF THE EARTH"), "day", ["Jesus 90 t0:hands"],
    "He also said:", [("Jesus", "You are the salt of the earth.")], props=[("tree", 160)], cam="push", kw=["SALT"]),
 sc(("DON'T HIDE", "YOUR LIGHT"), "night", ["Jesus 90 t0:raise"],
    "Nobody lights a lamp and hides it under a bowl. You put it on a stand, so it lights the whole house.", props=TOWN, cam="push2", kw=["HIDES"]),
 sc(("LET IT", "SHINE"), "golden", ["Jesus 90 t0:welcome", "Boy 40 t0:cheer", "Woman 145 f t0:cheer"],
    "So let your light shine, so people see your good works, and praise your Father in heaven.", props=[("tree", 160)], cam="pull", kw=["SHINE"]),
])
S("plank", "Matthew 7", "Humble", "Fix your own heart first, then help others gently. If you will,", [
 sc(("A LOG IN", "HIS EYE?!"), "day", ["Jesus 90 t0:point", "Pharisee 40 t0:point"],
    "Jesus described a man with a huge log stuck in his own eye, trying to help someone else.", props=TOWN, cam="snap", kw=["LOG"]),
 sc(("LET ME HELP", "YOU, BROTHER"), "day", ["Pharisee 60 t0:point", "Fisherman 130 f t0:hide_face"],
    "The man says to his friend:", [("Pharisee", "Hold still, there's a tiny speck in your eye.")], props=TOWN, cam="push", kw=["SPECK"]),
 sc(("YOU", "HYPOCRITE!"), "day", ["Jesus 90 t0:point"],
    "Jesus said:", [("Jesus", "First take the log out of your own eye. Then you will see clearly.")], props=TOWN, cam="push2", kw=["FIRST"]),
 sc(("DO NOT", "JUDGE"), "golden", ["Jesus 90 t0:welcome", "Woman 40 t0:pray", "Fisherman 145 f t0:pray"],
    "Do not judge others, he said, because the way you judge them is the way you will be judged.", props=OLIVE, cam="pull", kw=["JUDGE"]),
])
S("vine", "John 15", "Remain", "Stay connected to Jesus, and your life will bear fruit. If you will,", [
 sc(("A BRANCH", "CUT OFF"), "golden", ["Jesus 90 t0:offer"],
    "Jesus held up a broken branch from a grapevine. It was already dying.", props=OLIVE, cam="snap", kw=["DYING"]),
 sc(("I AM", "THE VINE"), "golden", ["Jesus 90 t0:point_up", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "He said:", [("Jesus", "I am the vine, you are the branches.")], props=OLIVE, cam="push", kw=["VINE"]),
 sc(("APART FROM ME,", "NOTHING"), "golden", ["Jesus 90 t0:hands"],
    "", [("Jesus", "If you remain in me, you will bear much fruit. Apart from me, you can do nothing.")], props=OLIVE, cam="push2", kw=["NOTHING"]),
 sc(("STAY", "CONNECTED"), "golden", ["Jesus 90 t0:welcome", "Peter 40 t0:pray", "John 145 f t0:pray"],
    "A branch doesn't try hard to grow grapes. It just stays connected. That's how we live with Jesus.", props=OLIVE, cam="pull", kw=["CONNECTED"]),
])
S("goodshepherd", "John 10", "Shepherd", "Jesus knows your name, and he would give his life for you. If you believe it,", [
 sc(("THE WOLF", "IS COMING!"), "dusk", ["Shepherd 60 t0:strike", "sheep 130"],
    "A wolf ran toward the sheep. The hired worker ran away. But one man stood his ground.", props=[("tree", 160)], cam="snap", kw=["WOLF"], quake=(0.3, 1.0)),
 sc(("I AM THE", "GOOD SHEPHERD"), "golden", ["Jesus 90 t0:welcome", "sheep 140"],
    "Jesus said:", [("Jesus", "I am the good shepherd. The good shepherd lays down his life for the sheep.")], props=[("tree", 160)], cam="push", kw=["SHEPHERD"]),
 sc(("HE CALLS", "THEM BY NAME"), "golden", ["Jesus 70 t0:point", "sheep 130"],
    "", [("Jesus", "My sheep know my voice. I know them, and they follow me.")], props=[("tree", 160)], cam="push2", kw=["VOICE"]),
 sc(("NO ONE CAN", "TAKE THEM"), "golden", ["Jesus 90 t0:hug", "sheep 140"],
    "And no one, he promised, can snatch them out of my hand.", props=[("tree", 160)], cam="pull", kw=["NO"]),
], mood="hope")
S("foxes", "Luke 9", "Follow", "Following Jesus costs something, and he's worth it all. If you'll follow,", [
 sc(("I'LL FOLLOW YOU", "ANYWHERE!"), "day", ["Fisherman 60 t0:raise", "Jesus 130 f t0:idle"],
    "A man ran up to Jesus, excited, and said:", [("Fisherman", "I will follow you wherever you go!")], props=TOWN, cam="snap", kw=["WHEREVER"]),
 sc(("NO PLACE", "TO SLEEP"), "dusk", ["Jesus 90 t0:talk"],
    "Jesus answered:", [("Jesus", "Foxes have holes, and birds have nests, but I have no place to lay my head.")], cam="push", kw=["NO"]),
 sc(("NOT", "RIGHT NOW..."), "day", ["Boy 120 f t0:talk", "Jesus 60 t0:welcome"],
    "Another man said: Lord, first let me go home and say goodbye. Jesus told him:", [("Jesus", "No one who looks back is fit for the kingdom of God.")], props=TOWN, cam="push2", kw=["BACK"]),
 sc(("ALL", "IN"), "golden", ["Jesus 90 t0:welcome", "Peter 40 t0:walk", "John 145 f t0:walk"],
    "Jesus doesn't want half your heart. He wants all of it, because he gave all of his.", props=OLIVE, cam="pull", kw=["ALL"]),
])
S("sift", "Luke 22", "Prayer", "Jesus prays for you when you're weak. If you believe it,", [
 sc(("SATAN ASKED", "FOR PETER"), "house", ["Jesus 70 t0:talk", "Peter 130 f t0:look_up"],
    "At the last supper, Jesus looked at Peter, and said something terrifying:", [("Jesus", "Simon, Satan has asked to sift you like wheat.")], props=[("table", 100)], cam="snap", kw=["SATAN"]),
 sc(("BUT I", "PRAYED FOR YOU"), "house", ["Jesus 90 t0:pray"],
    "Then he said:", [("Jesus", "But I have prayed for you, that your faith will not fail.")], props=[("table", 100)], cam="push", kw=["PRAYED"]),
 sc(("I'LL NEVER", "FALL!"), "house", ["Peter 90 t0:shout"],
    "Peter said:", [("Peter", "Lord, I'm ready to go to prison and to die with you!")], props=[("table", 100)], cam="push2", kw=["DIE"]),
 sc(("WHEN YOU", "COME BACK"), "golden", ["Jesus 60 t0:welcome", "Peter 120 f t0:kneel"],
    "Jesus knew Peter would fall that night. But he also said: when you come back, strengthen your brothers. And he did.", props=OLIVE, cam="pull", kw=["BACK"]),
])
S("fellback", "John 18", "I Am", "Jesus wasn't captured. He gave himself, for you. If you believe it,", [
 sc(("SOLDIERS", "FELL DOWN!"), "night", ["Soldier 60 t0:cower", "Soldier 120 t0:cower", "Jesus 155 f t0:idle"],
    "A whole squad of armed soldiers came to arrest Jesus, and fell flat on the ground.", props=OLIVE, cam="snap", kw=["SOLDIERS"], quake=(0.8, 1.6), flash=[0.8]),
 sc(("WHO ARE YOU", "LOOKING FOR?"), "night", ["Jesus 60 t0:idle", "Soldier 130 f t0:point", "Villain 160 f t0:idle"],
    "Judas led them to the garden, with torches and weapons. Jesus stepped forward and asked:", [("Jesus", "Who are you looking for?")], props=OLIVE, cam="push", kw=["TORCHES"]),
 sc(("I AM", "HE"), "night", ["Jesus 70 t0:raise", "Soldier 140 f t0:cower"],
    "They said: Jesus of Nazareth. He answered:", [("Jesus", "I am he.")], props=OLIVE, cam="push2", kw=["HE"], flash=[0.2], quake=(0.3, 1.0)),
 sc(("HE WENT", "WILLINGLY"), "night", ["Jesus 90 t0:hands", "Soldier 140 f t0:idle"],
    "At his words, they fell back. He could have walked away. Instead, he let them take him, to save us.", props=OLIVE, cam="pull", kw=["SAVE"]),
], mood="tense")
S("herodmock", "Luke 23", "Silent", "Jesus stayed silent so he could save you. If you're thankful,", [
 sc(("DO A", "MAGIC TRICK!"), "palace", ["King 120 f t0:laugh", "Jesus 60 t0:idle"],
    "King Herod was excited to finally meet Jesus. He wanted to see a miracle, like a magic show.", props=PAL, cam="snap", kw=["MIRACLE"]),
 sc(("HE SAID", "NOTHING"), "palace", ["King 120 f t0:shout", "Jesus 60 t0:idle"],
    "Herod asked him question after question. But Jesus didn't say a single word.", props=PAL, cam="push", kw=["SINGLE"]),
 sc(("THEY", "MOCKED HIM"), "palace", ["Soldier 40 t0:laugh", "Jesus 90 t0:idle", "King 145 f t0:laugh"],
    "So Herod and his soldiers laughed at him, put a fancy robe on him, and mocked him:", [("King", "Look at the king!")], props=PAL, cam="push2", kw=["MOCKED"]),
 sc(("LIKE A LAMB", "IN SILENCE"), "palace", ["Jesus 90 t0:idle"],
    "Isaiah wrote it centuries before: like a lamb, he did not open his mouth. He stayed silent, for us.", props=PAL, cam="pull", kw=["SILENT"]),
], mood="tense")
S("finished", "John 19", "Finished", "Jesus paid it all. Nothing is left for you to pay. If you believe it,", [
 sc(("IT IS", "FINISHED"), "storm", ["Mary 50 t0:hide_face", "John 140 f t0:look_up"],
    "Jesus' last words on the cross were just three words:", [("Jesus", "It is finished.")], props=[("cross", 95)], cam="snap", kw=["FINISHED"], quake=(1.5, 2.5)),
 sc(("PAID", "IN FULL"), "day", ["Pharisee 90 t0:offer"],
    "In Greek it was one word, tetelestai. It was written on receipts, and it meant: paid in full.", props=TOWN, cam="push", kw=["PAID"]),
 sc(("NOT", "I AM FINISHED"), "storm", ["Soldier 60 t0:look_up", "Woman 130 f t0:kneel"],
    "Jesus didn't say: I am finished. He said: it is finished. The debt of our sin was paid.", props=[("cross", 95)], cam="push2", kw=["DEBT"]),
 sc(("NOTHING", "LEFT TO PAY"), "golden", ["Woman 60 t0:praise", "Fisherman 120 f t0:praise"],
    "You can't add anything to it. You can only receive it.", props=TOWN, cam="pull", kw=["RECEIVE"]),
], mood="hope")
S("gocommission", "Matthew 28", "Go", "Jesus is with you always, to the very end. If you believe it,", [
 sc(("HIS LAST", "COMMAND"), "golden", ["Jesus 90 t0:point", "Peter 40 t0:look_up", "John 145 f t0:look_up"],
    "Before Jesus went back to heaven, he gave his followers one last mission.", props=OLIVE, cam="snap", kw=["MISSION"]),
 sc(("SOME", "DOUBTED"), "golden", ["Peter 60 t0:kneel", "John 120 f t0:hide_face"],
    "They saw him on the mountain and worshiped him, but some of them still doubted.", props=OLIVE, cam="push", kw=["DOUBTED"]),
 sc(("GO TO ALL", "NATIONS"), "golden", ["Jesus 90 t0:raise"],
    "Jesus said:", [("Jesus", "Go and make disciples of all nations, baptizing them, and teaching them.")], props=OLIVE, cam="push2", kw=["NATIONS"]),
 sc(("I AM WITH", "YOU ALWAYS"), "golden", ["Jesus 90 t0:welcome", "Peter 40 t0:pray", "John 145 f t0:pray"],
    "Then he made a promise:", [("Jesus", "And surely I am with you always, to the very end of the age.")], props=OLIVE, cam="pull", kw=["ALWAYS"]),
], mood="hope")
S("door", "Revelation 3", "Open", "Jesus is knocking. Open the door. If you will,", [
 sc(("SOMEONE IS", "KNOCKING"), "night", ["Jesus 90 t0:strike"],
    "Someone is standing outside a door, knocking, and waiting.", props=TOWN, cam="snap", kw=["KNOCKING"]),
 sc(("I STAND", "AT THE DOOR"), "night", ["Jesus 90 t0:talk"],
    "Jesus said:", [("Jesus", "Here I am! I stand at the door and knock.")], props=TOWN, cam="push", kw=["DOOR"]),
 sc(("NO HANDLE", "OUTSIDE"), "house", ["Woman 90 t0:look_up"],
    "Jesus is gentle. He never breaks the door down, and he never forces his way into your life. He waits for you to open it.", cam="push2", kw=["OPEN"]),
 sc(("I WILL", "COME IN"), "house", ["Jesus 60 t0:welcome", "Woman 120 f t0:eat"],
    "", [("Jesus", "If anyone hears my voice and opens the door, I will come in, and eat with them.")], props=[("table", 120)], cam="pull", kw=["COME"]),
], mood="hope")
S("cannotstop", "Acts 4", "Bold", "Ordinary people with Jesus can change the world. If you believe it,", [
 sc(("STOP TALKING", "ABOUT JESUS!"), "temple", ["Priest 120 f t0:point", "Peter 50 t0:idle", "John 85 t0:idle"],
    "The most powerful leaders in Jerusalem ordered two fishermen:", [("Priest", "Never speak or teach in the name of Jesus again!")], props=TEMPLE, cam="snap", kw=["NEVER"]),
 sc(("UNEDUCATED", "FISHERMEN"), "temple", ["Pharisee 90 t0:talk"],
    "They were amazed at how bold Peter and John were. They were ordinary men, and they realized: these men had been with Jesus.", props=TEMPLE, cam="push", kw=["JESUS"]),
 sc(("WE CANNOT", "STOP"), "temple", ["Peter 60 t0:point_up", "John 120 f t0:raise"],
    "Peter answered:", [("Peter", "We cannot stop speaking about what we have seen and heard!")], props=TEMPLE, cam="push2", kw=["CANNOT"]),
 sc(("THE PLACE", "SHOOK"), "house", ["Peter 60 t0:pray", "John 120 f t0:pray", "Woman 155 f t0:pray"],
    "Then they prayed for courage, and the whole place shook. And they spoke boldly.", cam="pull", kw=["SHOOK"], quake=(0.5, 1.5)),
])
S("lydia", "Acts 16", "Open", "God opens hearts. Ask him to open yours. If you will,", [
 sc(("A RICH WOMAN", "BY THE RIVER"), "shore", ["Queen 90 t0:pray"],
    "A rich businesswoman who sold expensive purple cloth was praying by the river, outside the city.", props=[("tree", 160)], cam="snap", kw=["PURPLE"]),
 sc(("PAUL", "SAT DOWN"), "shore", ["Paul 60 t0:talk", "Queen 130 f t0:look_up"],
    "Paul and his friends came and sat with the women there, and told them about Jesus.", props=[("tree", 160)], cam="push", kw=["JESUS"]),
 sc(("GOD OPENED", "HER HEART"), "shore", ["Queen 90 t0:raise"],
    "The Bible says: the Lord opened her heart. She believed, and was baptized, with her whole family.", props=[("tree", 160)], cam="push2", kw=["HEART"], flash=[0.4]),
 sc(("COME", "STAY WITH ME"), "house", ["Queen 60 t0:welcome", "Paul 130 f t0:bow"],
    "Then she said:", [("Queen", "If you believe I'm faithful to the Lord, come and stay at my house.")], cam="pull", kw=["HOUSE"]),
])
S("agabus", "Acts 21", "Ready", "Love for Jesus is stronger than fear. If yours is,", [
 sc(("HE TIED", "HIMSELF UP"), "house", ["Elder 90 t0:hands"],
    "A prophet took Paul's belt, and tied up his own hands and feet with it.", cam="snap", kw=["BELT"]),
 sc(("THIS WILL", "HAPPEN TO PAUL"), "house", ["Elder 70 t0:point", "Paul 140 f t0:idle"],
    "Then he said:", [("Elder", "The owner of this belt will be tied up like this in Jerusalem.")], cam="push", kw=["JERUSALEM"]),
 sc(("PLEASE", "DON'T GO!"), "house", ["Woman 40 t0:hide_face", "Peter 85 t0:hands", "Paul 130 f t0:idle"],
    "Everyone begged Paul with tears not to go. But Paul said:", [("Paul", "Why are you breaking my heart? I am ready to die for the name of Jesus.")], cam="push2", kw=["READY"]),
 sc(("THE LORD'S", "WILL BE DONE"), "golden", ["Paul 90 t0:walk w140@0-3", "Woman 40 t0:pray"],
    "So they stopped, and said: the Lord's will be done.", props=TOWN, cam="pull", kw=["WILL"]),
])
S("angelstorm", "Acts 27", "Courage", "God keeps his promises in the middle of your storm. If you believe it,", [
 sc(("14 DAYS", "IN A STORM"), "storm", ["Fisherman 60 t0:cower", "Soldier 120 f t0:cower"],
    "For fourteen days the ship was smashed by a storm. No sun, no stars. Everyone gave up hope.", props=[("boat", 90)], cam="snap", kw=["FOURTEEN"], quake=(0.2, 2.5)),
 sc(("AN ANGEL", "AT NIGHT"), "night", ["Paul 70 t0:kneel", "Angel 130 f y236 t0:raise"],
    "Then an angel stood by Paul in the night, and said:", [("Angel", "Do not be afraid, Paul. God has given you the lives of everyone sailing with you.")], cam="push", kw=["ANGEL"], flash=[0.4]),
 sc(("KEEP UP", "YOUR COURAGE!"), "storm", ["Paul 90 t0:raise", "Soldier 40 t0:look_up"],
    "Paul stood up and shouted:", [("Paul", "Keep up your courage! I have faith in God!")], props=[("boat", 140)], cam="push2", kw=["COURAGE"]),
 sc(("ALL 276", "SURVIVED"), "shore", ["Paul 60 t0:praise", "Fisherman 120 f t0:cheer"],
    "The ship broke apart, but all two hundred seventy six people made it safely to land.", cam="pull", kw=["SAFELY"]),
], mood="hope")
S("love13", "1 Corinthians 13", "Love", "Love like God loves you. If you will,", [
 sc(("WITHOUT LOVE", "IT'S NOTHING"), "prison", ["Paul 90 t0:talk"],
    "Paul wrote: if I could speak every language, and had faith to move mountains, but had no love, I would be nothing.", cam="snap", kw=["NOTHING"]),
 sc(("LOVE IS", "PATIENT"), "golden", ["Woman 60 t0:hug", "Girl 105 f t0:hug"],
    "Then he wrote:", [("Paul", "Love is patient, love is kind. It does not envy, it does not boast.")], props=TOWN, cam="push", kw=["PATIENT", "KIND"]),
 sc(("IT NEVER", "GIVES UP"), "golden", ["Elder 60 t0:hug", "Boy 105 f t0:hug"],
    "", [("Paul", "Love always protects, always trusts, always hopes. Love never fails.")], props=TOWN, cam="push2", kw=["NEVER"]),
 sc(("THE", "GREATEST"), "golden", ["Jesus 90 t0:welcome", "Woman 40 t0:pray", "Boy 145 f t0:pray"],
    "Faith, hope, and love. But the greatest of these is love.", props=OLIVE, cam="pull", kw=["GREATEST"]),
], mood="hope")
S("separate", "Romans 8", "Loved", "Nothing can separate you from God's love. If you believe it,", [
 sc(("NOTHING", "CAN STOP IT"), "storm", ["Paul 90 t0:raise"],
    "Paul wrote the most powerful promise in the Bible about God's love.", cam="snap", kw=["LOVE"]),
 sc(("TROUBLE?", "DANGER?"), "prison", ["Paul 90 t0:hands"],
    "He asked:", [("Paul", "Who can separate us from the love of Christ? Trouble? Hunger? Danger?")], cam="push", kw=["SEPARATE"]),
 sc(("NOT EVEN", "DEATH"), "night", ["Paul 90 t0:point_up"],
    "", [("Paul", "Neither death nor life, nor angels nor demons, nor anything in all creation.")], cam="push2", kw=["DEATH"]),
 sc(("NOTHING.", "EVER."), "golden", ["Paul 60 t0:praise", "Woman 120 f t0:praise"],
    "Nothing can separate us from the love of God that is in Christ Jesus our Lord.", props=TOWN, cam="pull", kw=["NOTHING"]),
], mood="hope")
# ---- Old Testament
S("bargain", "Genesis 18", "Pray", "God loves it when you pray for others. If you will,", [
 sc(("HE BARGAINED", "WITH GOD"), "dusk", ["Elder 90 t0:hands"],
    "Abraham did something bold. He started bargaining with God to save a city.", props=TENTS, cam="snap", kw=["BOLD"]),
 sc(("WHAT IF", "50?"), "dusk", ["Elder 90 t0:talk"],
    "God was going to judge Sodom. Abraham asked:", [("Elder", "What if there are fifty good people there? Will you destroy it?")], props=TENTS, cam="push", kw=["FIFTY"]),
 sc(("45? 30?", "20? 10?"), "dusk", ["Elder 90 t0:kneel"],
    "God said: for fifty, I will spare it. Abraham kept going: forty five, thirty, twenty, ten.", props=TENTS, cam="push2", kw=["TEN"]),
 sc(("FOR 10", "I WILL SPARE IT"), "night", ["Elder 90 t0:look_up"],
    "And God answered:", [("God", "For the sake of ten, I will not destroy it.")], props=TENTS, cam="pull", kw=["SPARE"], flash=[0.3]),
])
S("sarahlaugh", "Genesis 18", "Laugh", "Nothing is too hard for God. If you believe it,", [
 sc(("SHE LAUGHED", "AT GOD"), "day", ["Woman 90 t0:laugh"],
    "A ninety year old woman was hiding in a tent, and laughed at what God had just said.", props=TENTS, cam="snap", kw=["NINETY"]),
 sc(("A BABY", "NEXT YEAR"), "day", ["Angel 60 y236 t0:point", "Elder 130 f t0:look_up"],
    "Three visitors came to Abraham, and one of them said:", [("Angel", "This time next year, your wife Sarah will have a son.")], props=TENTS, cam="push", kw=["SON"]),
 sc(("IS ANYTHING", "TOO HARD?"), "day", ["Angel 90 y236 t0:raise"],
    "Sarah thought: I'm too old! But the Lord said:", [("God", "Why did Sarah laugh? Is anything too hard for the Lord?")], props=TENTS, cam="push2", kw=["HARD"]),
 sc(("THEY NAMED", "HIM LAUGHTER"), "golden", ["Woman 60 t0:carry", "Elder 120 f t0:praise"],
    "A year later, Sarah held her baby boy. They named him Isaac, which means laughter.", props=TENTS, cam="pull", kw=["LAUGHTER"]),
], mood="hope")
S("stars", "Genesis 15", "Trust", "God's promises are bigger than the stars. If you trust him,", [
 sc(("COUNT THE", "STARS"), "night", ["Elder 90 t0:look_up"],
    "God took an old man outside at night, and told him to count the stars.", props=TENTS, cam="snap", kw=["STARS"]),
 sc(("I HAVE", "NO CHILDREN"), "night", ["Elder 90 t0:hands"],
    "Abraham was sad. He said:", [("Elder", "Lord, what can you give me? I have no children.")], props=TENTS, cam="push", kw=["CHILDREN"]),
 sc(("SO SHALL", "YOUR CHILDREN BE"), "night", ["Elder 90 t0:raise"],
    "God said:", [("God", "Look at the sky. Count the stars if you can. That's how many your children will be.")], props=TENTS, cam="push2", kw=["COUNT"], flash=[0.5]),
 sc(("HE", "BELIEVED"), "night", ["Elder 90 t0:pray"],
    "Abraham believed God, and God counted it as righteousness.", props=TENTS, cam="pull", kw=["BELIEVED"]),
], mood="hope")
S("jethro", "Exodus 18", "Help", "You don't have to carry everything alone. If you need help, ask for it,", [
 sc(("MOSES WAS", "BURNING OUT"), "desert", ["Moses 90 t0:hide_face"],
    "From morning until night, Moses sat judging every problem of over a million people, by himself.", props=TENTS, cam="snap", kw=["MILLION"]),
 sc(("THIS IS", "NOT GOOD"), "desert", ["Elder 120 f t0:point", "Moses 60 t0:look_up"],
    "His father in law Jethro watched, and said:", [("Elder", "What you are doing is not good. You will wear yourself out.")], props=TENTS, cam="push", kw=["GOOD"]),
 sc(("SHARE", "THE LOAD"), "desert", ["Elder 90 t0:talk"],
    "", [("Elder", "Choose faithful men to help you. They will carry the load with you.")], props=TENTS, cam="push2", kw=["HELP"]),
 sc(("MOSES", "LISTENED"), "golden", ["Moses 60 t0:welcome", "Shepherd 110 f t0:bow", "Fisherman 150 f t0:bow"],
    "Moses was humble enough to listen. He chose leaders, and everyone was helped.", props=TENTS, cam="pull", kw=["LISTEN"]),
])
S("daughters", "Numbers 27", "Brave", "God hears the people others ignore. If you believe it,", [
 sc(("5 SISTERS", "STOOD UP"), "desert", ["Girl 40 t0:idle", "Woman 90 t0:raise", "Girl 140 t0:idle"],
    "Five sisters walked up in front of Moses and the whole nation. Women never did that.", props=TENTS, cam="snap", kw=["FIVE"]),
 sc(("OUR FATHER", "HAD NO SONS"), "desert", ["Woman 70 t0:talk", "Moses 140 f t0:idle"],
    "They said:", [("Woman", "Our father died with no sons. Why should his name disappear? Give us land too!")], props=TENTS, cam="push", kw=["LAND"]),
 sc(("MOSES", "ASKED GOD"), "night", ["Moses 90 t0:kneel"],
    "Moses didn't know the answer, so he brought their case to the Lord.", props=TENTS, cam="push2", kw=["LORD"]),
 sc(("THEY", "ARE RIGHT"), "golden", ["Woman 60 t0:cheer", "Girl 110 f t0:cheer", "Girl 150 f t0:cheer"],
    "And God said:", [("God", "What the daughters of Zelophehad say is right.")], props=TENTS, cam="pull", kw=["RIGHT"], flash=[0.3]),
], mood="hope")
S("myhouse", "Joshua 24", "Serve", "Make your choice today. If you'll serve the Lord,", [
 sc(("CHOOSE", "TODAY"), "golden", ["Elder 90 t0:point"],
    "Joshua was now a very old man. He had led Israel into the promised land, and won every battle. Now he gathered the whole nation for one final challenge.", props=TOWN, cam="snap", kw=["FINAL"]),
 sc(("WHO WILL", "YOU SERVE?"), "golden", ["Elder 90 t0:talk", "Fisherman 40 t0:look_up", "Woman 145 f t0:look_up"],
    "He said:", [("Elder", "Choose for yourselves this day whom you will serve.")], props=TOWN, cam="push", kw=["CHOOSE"]),
 sc(("AS FOR", "ME..."), "golden", ["Elder 90 t0:raise"],
    "Then he said the words that people still put on their walls:", [("Elder", "But as for me and my house, we will serve the Lord.")], props=TOWN, cam="push2", kw=["HOUSE"]),
 sc(("WE WILL", "TOO!"), "golden", ["Fisherman 50 t0:cheer", "Woman 100 t0:cheer", "Boy 145 f t0:cheer"],
    "And all the people shouted:", [("Crowd", "We will serve the Lord!")], props=TOWN, cam="pull", kw=["SERVE"]),
], mood="hope")
S("fleece", "Judges 6", "Patient", "God is patient with your doubts. If you're thankful for that,", [
 sc(("A WET", "WOOL FLEECE"), "dawn", ["Soldier 90 t0:offer"],
    "A scared man squeezed a whole bowl of water out of a piece of wool, while the ground around it was dry.", cam="snap", kw=["WATER"]),
 sc(("SHOW ME", "A SIGN"), "night", ["Soldier 90 t0:look_up"],
    "Gideon was afraid to lead the army. He asked God:", [("Soldier", "If you will save Israel through me, make this wool wet, and the ground dry.")], cam="push", kw=["SIGN"]),
 sc(("ONE", "MORE TIME"), "night", ["Soldier 90 t0:kneel"],
    "God did it. But Gideon asked again:", [("Soldier", "Don't be angry with me. This time, let the wool be dry and the ground wet.")], cam="push2", kw=["AGAIN"]),
 sc(("GOD", "DID IT AGAIN"), "dawn", ["Soldier 90 t0:praise"],
    "And God did that too. He was patient with Gideon's fear.", cam="pull", kw=["PATIENT"], flash=[0.4]),
])
S("abigail", "1 Samuel 25", "Peace", "One wise, kind word can stop a disaster. If you'll be a peacemaker,", [
 sc(("400 MEN", "READY TO KILL"), "dusk", ["David 70 t0:strike", "Soldier 130 t0:strike"],
    "David and four hundred men grabbed their swords, ready to wipe out a whole household.", cam="snap", kw=["FOUR", "HUNDRED"], quake=(0.4, 1.2)),
 sc(("A RUDE", "RICH MAN"), "day", ["Villain 90 t0:laugh"],
    "A rich man named Nabal had insulted David, after David's men protected his sheep for months.", props=TENTS, cam="push", kw=["INSULTED"]),
 sc(("SHE", "STEPPED IN"), "dusk", ["Woman 60 t0:kneel", "David 130 f t0:idle"],
    "Then his wife Abigail rode out with food, bowed down, and said:", [("Woman", "Please, my lord, don't carry this guilt. Let the Lord fight your battles.")], cam="push2", kw=["GUILT"]),
 sc(("BLESSED", "BE YOU"), "golden", ["David 60 t0:welcome", "Woman 130 f t0:bow"],
    "David put down his sword:", [("David", "Blessed be the Lord who sent you today, and blessed be your wisdom.")], cam="pull", kw=["WISDOM"]),
])
S("ebenezer", "1 Samuel 7", "Ebenezer", "Remember how far God has brought you. If he helped you,", [
 sc(("THUNDER", "WON THE BATTLE"), "storm", ["Soldier 60 t0:flee w-30@0.8-5", "Villain 120 t0:flee w-20@0.6-5"],
    "The enemy army was charging, when God thundered so loudly from heaven that they ran in panic.", cam="snap", kw=["THUNDERED"], quake=(0.2, 1.5), flash=[0.3, 1.2]),
 sc(("THEY WERE", "TERRIFIED"), "day", ["Fisherman 60 t0:cower", "Boy 120 f t0:cower"],
    "Israel had been afraid. They begged Samuel:", [("Fisherman", "Don't stop crying out to the Lord for us!")], props=TOWN, cam="push", kw=["CRYING"]),
 sc(("HE", "PRAYED"), "dawn", ["Elder 90 t0:raise"],
    "Samuel offered a lamb, and cried out to God. And God answered.", props=[("altar", 140)], cam="push2", kw=["ANSWERED"]),
 sc(("THUS FAR", "THE LORD HELPED"), "golden", ["Elder 90 t0:point_up"],
    "Samuel set up a stone and named it Ebenezer, saying: | Ebenezer means stone of help.", [("Elder", "Thus far, the Lord has helped us.")], props=[("altar", 140)], cam="pull", kw=["HELPED"]),
], mood="tense")
S("psalm23", "Psalm 23", "Shepherd", "The Lord is your shepherd. You will lack nothing. If you believe it,", [
 sc(("THE MOST", "LOVED POEM"), "night", ["David 90 s1.4 t0:pray", "sheep 140"],
    "A young shepherd boy, sitting with his sheep under the stars, wrote the most loved poem in history.", props=[("tree", 160)], cam="snap", kw=["SHEPHERD"]),
 sc(("THE LORD IS", "MY SHEPHERD"), "golden", ["David 90 s1.4 t0:raise", "sheep 140"],
    "", [("David", "The Lord is my shepherd. I lack nothing.")], props=[("tree", 160)], cam="push", kw=["SHEPHERD"]),
 sc(("THE DARKEST", "VALLEY"), "dusk", ["David 90 s1.4 t0:look_up", "sheep 140"],
    "", [("David", "Even though I walk through the darkest valley, I will fear no evil, for you are with me.")], cam="push2", kw=["FEAR"]),
 sc(("GOODNESS", "WILL FOLLOW ME"), "golden", ["David 90 s1.4 t0:praise", "sheep 140"],
    "", [("David", "Surely goodness and love will follow me all the days of my life.")], props=[("tree", 160)], cam="pull", kw=["GOODNESS"]),
], mood="hope")
S("nineveh", "Jonah 3", "Mercy", "It's never too late to turn back to God. If you believe it,", [
 sc(("40 DAYS", "AND YOU'RE DONE!"), "day", ["Elder 90 t0:shout"],
    "A prophet walked into the biggest, most violent city in the world, shouting one message:", [("Elder", "Forty more days, and Nineveh will be destroyed!")], props=TOWN, cam="snap", kw=["FORTY"]),
 sc(("THE WHOLE CITY", "BELIEVED"), "day", ["Fisherman 50 t0:kneel", "Woman 100 t0:kneel", "Boy 145 f t0:kneel"],
    "And the people believed God. Everyone, from the greatest to the least, stopped eating and turned from evil.", props=TOWN, cam="push", kw=["BELIEVED"]),
 sc(("THE KING", "TOOK OFF HIS CROWN"), "palace", ["King 90 t0:kneel"],
    "Even the king got off his throne, and said:", [("King", "Who knows? God may turn and have mercy on us.")], props=PAL, cam="push2", kw=["MERCY"]),
 sc(("GOD", "SAW IT"), "golden", ["Woman 60 t0:praise", "Fisherman 120 f t0:praise"],
    "When God saw them turn from their evil ways, he had compassion, and did not destroy them.", props=TOWN, cam="pull", kw=["COMPASSION"]),
], mood="hope")
S("potter", "Jeremiah 18", "Clay", "You're never too broken for God to reshape. If you believe it,", [
 sc(("THE POT", "BROKE"), "house", ["Elder 90 t0:hide_face"],
    "God sent Jeremiah to watch a potter at work. Suddenly, the pot in his hands collapsed.", cam="snap", kw=["COLLAPSED"]),
 sc(("HE DIDN'T", "THROW IT AWAY"), "house", ["Fisherman 90 t0:dig"],
    "But the potter didn't throw the clay away. He shaped it into a new pot, just the way he wanted.", cam="push", kw=["NEW"]),
 sc(("LIKE CLAY", "IN HIS HANDS"), "house", ["Elder 90 t0:look_up"],
    "Then God said:", [("God", "Like clay in the potter's hand, so are you in my hand.")], cam="push2", kw=["CLAY"], flash=[0.3]),
 sc(("HE CAN", "REMAKE YOU"), "golden", ["Elder 90 t0:praise"],
    "Your mistakes don't make God give up on you. He can make something beautiful again.", props=TOWN, cam="pull", kw=["BEAUTIFUL"]),
], mood="hope")
S("field", "Jeremiah 32", "Hope", "God's promises are worth investing in, even in hard times. If you trust him,", [
 sc(("HE BOUGHT LAND", "IN A WAR ZONE"), "prison", ["Elder 90 t0:offer"],
    "The enemy army was surrounding the city. And Jeremiah, sitting in prison, bought a field.", cam="snap", kw=["FIELD"]),
 sc(("EVERYONE THOUGHT", "HE WAS CRAZY"), "prison", ["Soldier 120 f t0:laugh", "Elder 60 t0:idle"],
    "Babylon was about to take everything. Land was worthless.", cam="push", kw=["WORTHLESS"]),
 sc(("GOD", "TOLD HIM TO"), "prison", ["Elder 90 t0:look_up"],
    "But God had told him:", [("God", "Houses and fields will again be bought in this land.")], cam="push2", kw=["AGAIN"]),
 sc(("NOTHING IS", "TOO HARD"), "golden", ["Elder 90 t0:pray"],
    "Jeremiah prayed: | And seventy years later, the people came home.", [("Elder", "Ah, Lord God, nothing is too hard for you.")], props=TOWN, cam="pull", kw=["NOTHING"]),
], mood="hope")
S("habakkuk", "Habakkuk 3", "Joy", "Even when nothing goes right, you can still rejoice in God. If you will,", [
 sc(("EVERYTHING", "FAILED"), "dusk", ["Elder 90 t0:look_up"],
    "The crops were dead, the trees were empty, and the barns had no animals. And a prophet sang.", props=[("tree", 40)], cam="snap", kw=["SANG"]),
 sc(("THOUGH THE", "FIG TREE..."), "dusk", ["Elder 90 t0:hands"],
    "Habakkuk wrote:", [("Elder", "Though the fig tree does not bud, and there are no grapes on the vines,")], props=[("tree", 40)], cam="push", kw=["FIG"]),
 sc(("YET I WILL", "REJOICE"), "golden", ["Elder 90 t0:raise"],
    "", [("Elder", "Yet I will rejoice in the Lord! I will be joyful in God my Savior.")], props=[("tree", 40)], cam="push2", kw=["REJOICE"]),
 sc(("FEET LIKE", "A DEER"), "golden", ["Elder 90 t0:praise"],
    "", [("Elder", "The Lord is my strength. He makes my feet like the feet of a deer.")], props=[("tree", 40)], cam="pull", kw=["STRENGTH"]),
], mood="hope")
S("jabez", "1 Chronicles 4", "Bless", "God loves to answer bold, honest prayers. If you'll pray,", [
 sc(("HIS NAME", "MEANT PAIN"), "day", ["Woman 90 t0:carry"],
    "His mother named him Jabez, which means pain, because his birth was so painful.", props=TOWN, cam="snap", kw=["PAIN"]),
 sc(("A LIFE", "OF PAIN?"), "dusk", ["Shepherd 90 t0:hide_face"],
    "Imagine growing up with a name like that. But Jabez didn't let it define him.", cam="push", kw=["NAME"]),
 sc(("BLESS ME,", "LORD"), "night", ["Shepherd 90 t0:kneel"],
    "He prayed:", [("Shepherd", "Oh that you would bless me, and expand my territory, and keep me from harm!")], cam="push2", kw=["BLESS"]),
 sc(("GOD", "GRANTED IT"), "golden", ["Shepherd 90 t0:praise"],
    "And God granted his request. The Bible says Jabez was more honored than his brothers.", props=TOWN, cam="pull", kw=["GRANTED"]),
], mood="hope")
S("melchizedek", "Genesis 14", "Bless", "Give God the glory for every victory. If you will,", [
 sc(("A MYSTERY", "KING"), "golden", ["Priest 90 t0:offer"],
    "A mysterious king appeared out of nowhere, carrying bread and wine.", props=TENTS, cam="snap", kw=["MYSTERIOUS"]),
 sc(("ABRAHAM", "WON THE WAR"), "dusk", ["Elder 70 t0:raise", "Soldier 130 f t0:cheer"],
    "Abraham had just rescued his nephew Lot, beating four kings with only three hundred eighteen men.", props=TENTS, cam="push", kw=["RESCUED"]),
 sc(("BLESSED", "BE ABRAHAM"), "golden", ["Priest 60 t0:raise", "Elder 130 f t0:kneel"],
    "The king Melchizedek, priest of God Most High, blessed him:", [("Priest", "Blessed be God Most High, who delivered your enemies into your hand.")], props=TENTS, cam="push2", kw=["BLESSED"]),
 sc(("A PICTURE", "OF JESUS"), "golden", ["Jesus 90 t0:welcome"],
    "A king and priest, with bread and wine. Centuries later, the Bible says Jesus is a priest forever, like Melchizedek.", props=OLIVE, cam="pull", kw=["FOREVER"]),
], mood="hope")
S("eagles", "Isaiah 40", "Strength", "If you're tired today, wait on the Lord. He will renew your strength. If you need it,", [
 sc(("EVEN YOUNG MEN", "FALL"), "dusk", ["Soldier 90 t0:kneel"],
    "Even the strongest young men get tired, stumble, and fall.", cam="snap", kw=["FALL"]),
 sc(("TIRED", "AND WEAK"), "night", ["Woman 90 t0:hide_face"],
    "God's people were exhausted, and felt forgotten. But Isaiah said:", [("Elder", "The Lord does not grow tired or weary. He gives strength to the weary.")], props=TOWN, cam="push", kw=["STRENGTH"]),
 sc(("WINGS LIKE", "EAGLES"), "golden", ["Elder 90 t0:raise"],
    "", [("Elder", "Those who hope in the Lord will renew their strength. They will soar on wings like eagles.")], cam="push2", kw=["EAGLES"], flash=[0.5]),
 sc(("RUN AND NOT", "GROW WEARY"), "golden", ["Boy 40 t0:cheer", "Woman 90 t0:praise", "Soldier 140 f t0:cheer"],
    "", [("Elder", "They will run and not grow weary, they will walk and not be faint.")], props=TOWN, cam="pull", kw=["RUN"]),
], mood="hope")
