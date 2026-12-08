import json
import re

INPUT_FILE = "index.html"
OUTPUT_FILE = "index_fixed.html"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    html = f.read()

# 1. HTML intro section replacements
html = html.replace("V&#x101;kdevis", "V&#x101;gdev&#x12B;s").replace("Godess", "Goddess")

# 2. Extract and parse `const DATA = {...}` safely
marker = "const DATA = "
start_idx = html.find(marker)
if start_idx == -1:
    raise ValueError("Could not find `const DATA = ` in index.html")

json_start = start_idx + len(marker)
decoder = json.JSONDecoder()
data, json_end = decoder.raw_decode(html, json_start)

# 3. All replacements in one list
all_replacements = [
    ("and tanght the Vedas", "and taught the Vedas"),
    ("out of the sacrifi cial fire", "out of the sacrificial fire"),
    ("Vāmakeś varatantra", "Vāmakeśvaratantra"),
    ("and her redcomplexion is", "and her red complexion is"),
    ("saying, wrath is elephanthook.", "saying, wrath is elephant hook."),
    ("noose and the elephanthook of Her", "noose and the elephant hook of Her"),
    ("which has no beginuing nor end", "which has no beginning nor end"),
    ("are of three kindsgross, subtle", "are of three kinds — gross, subtle"),
    ("and the mangoflower.", "and the mango flower."),
    ("The Trantrarāja says", "The Tantrarāja says"),
    ("the noose is ihe Mantra", "the noose is the Mantra"),
    ("The names 9, 10 and 11 contains", "The names 9, 10 and 11 contain"),
    ("Rosyeffulgenceas precribed for", "Rosy effulgence as prescribed for"),
    ("newly blown champaka tower", "newly blown champaka flower"),
    (
        "these two small leaves are separated but not yet separated; the joined at the root.",
        "these two small leaves are separated, yet joined at the root.",
    ),
    ("sixteensyllabled mantra", "sixteen-syllabled mantra"),
    ("threesyllabled Mantra", "three-syllabled Mantra"),
    ("who are sound by earthly desires", "who are bound by earthly desires"),
    ("that priceless gemthe love", "that priceless gem, the love"),
    ("makes visible the threefolds of", "makes visible the three folds of"),
    ("The Selfshining, pure being", "The Self-shining, pure being"),
    ("by sup porting the Universe", "by supporting the Universe"),
    ("(ou worshippers)", "(our worshippers)"),
    ("selfshining, unchangeable", "self-shining, unchangeable"),
    ("has the cresent moon", "has the crescent moon"),
    ("twentyfive in number", "twenty-five in number"),
    ("twentyfive walls", "twenty-five walls"),
    ("twentyfive Tattvas", "twenty-five Tattvas"),
    ("city is surrouned by nectar", "city is surrounded by nectar"),
    ("city (Purornagara) means", "city (Pur or nagara) means"),
    ("Cintāmaṇi honse is explained", "Cintāmaṇi house is explained"),
    ("thousand petalled lotus", "thousand-petalled lotus"),
    ("thousandpetalled lotus", "thousand-petalled lotus"),
    ("eightpetalled", "eight-petalled"),
    ("twelvepetalled", "twelve-petalled"),
    ("sixteenpetalled", "sixteen-petalled"),
    ("fourpetalled lotus", "four-petalled lotus"),
    ("tenpetalled lotus", "ten-petalled lotus"),
    ("twopetalled lotus", "two-petalled lotus"),
    ("oceanlike lakes", "ocean-like lakes"),
    ("is Sivathat ownership", "is Śiva; that ownership"),
    ("the allpervading quality", "the all-pervading quality"),
    ("separate assem blies in", "separate assemblies in"),
    ("The Chaitanyawho enters", "The Caitanya who enters"),
    ("wno is all experience", "who is all experience"),
    ("Vaibava is allpervading", "Vaibhava is all-pervading"),
    ("impermanancy, pain, etc.", "impermanence, pain, etc."),
    ("the involation of the universe", "the involution of the universe"),
    ("he is allpervading", "he is all-pervading"),
    ("from the elephantgoad of", "from the elephant-goad of"),
    ("countless senseimpressions", "countless sense-impressions"),
    ("endless senseimpressions", "endless sense-impressions"),
    ("enjoyment of unparalelled bliss", "enjoyment of unparalleled bliss"),
    ("known as the 'anmarried'", "known as the 'unmarried'"),
    ("selfdependence is manifest", "self-dependence is manifest"),
    ("Yogin's selfdependence is", "Yogin's self-dependence is"),
    ("The selfdependence of", "The self-dependence of"),
    ("and seven angies, was", "and seven angles, was"),
    ("That is to sey, when", "That is to say, when"),
    ("attended by mantriui who", "attended by Mantriṇī who"),
    ("the duskycoloured deity", "the dusky-coloured deity"),
    ("the Mantra, i.c., becomes", "the Mantra, i.e., becomes"),
    ("of the Vidyabody is", "of the Vidyā-body is"),
    ("state of selfexperience", "state of self-experience"),
    ("he becomes selfconscious.", "he becomes self-conscious."),
    ("When he ob.ains strength", "When he obtains strength"),
    ("Killing that, the glazing the strong desire", "Killing that, the slaying of the strong desire"),
    ("the great Ganera which", "the great Gaṇeśa which"),
    ("Manlion, Dwarf", "Man-lion, Dwarf"),
    ("Lalitop khyāna", "Lalitopākhyāna"),
    ("the sixsyllabled", "the six-syllabled"),
    ("the lifegiving medicine", "the life-giving medicine"),
    ("in the form of gidya", "in the form of vidyā"),
    ("in an esotric manner", "in an esoteric manner"),
    ("the fifteen syllabled mantra", "the fifteen-syllabled mantra"),
    ("reflection of Iness,'", "reflection of I-ness,'"),
    ("fifteensyllabled mantra", "fifteen-syllabled mantra"),
    ("enumerate twentytwo lotuses", "enumerate twenty-two lotuses"),
    ("here thirtytwo lotuses", "here thirty-two lotuses"),
    ("are thirtytwo lotuses", "are thirty-two lotuses"),
    ("unbroken b revealing it", "unbroken by revealing it"),
    ("Burnell's cataloguc of", "Burnell's catalogue of"),
    ("Vicompletely and Bheda", "Vi — completely and Bheda"),
    ("In really speaking", "Really speaking"),
    ("fibre of the lotus stock", "fibre of the lotus stalk"),
    ("Biting the pericarp pericarp of a lotus", "Biting the pericarp of a lotus"),
    ("becomes liquified by", "becomes liquefied by"),
    ("having liquified (the moon's", "having liquefied (the moon's"),
    ("seventytwo thousand channels", "seventy-two thousand channels"),
    ("Manmatha; and and to give life.", "Manmatha; and to give life."),
    ("MImām sakavāda kautūhala", "Mīmāṃsākavādakautūhala"),
    ("he is a Sanyasin, he", "he is a Sannyāsin, he"),
    ("difficulties and discases, the", "difficulties and diseases, the"),
    ("the Yogasleep, the universe", "the Yoga-sleep, the universe"),
    ("saffronflavoured", "saffron-flavoured"),
    ("selfconsciousness", "self-consciousness"),
    ("relativedifference", "relative difference"),
    ("blissconferring", "bliss-conferring"),
    ("selfknowledge", "self-knowledge"),
    ("abovementioned", "above-mentioned"),
    ("Svachchandaabove", "Svachchanda above"),
    ("existenceknowledgebliss", "existence-knowledge-bliss"),
    ("he.wishes", "he wishes"),
    ("JIva.The", "Jīva. The"),
    ("UjjayinI", "Ujjayinī"),
    ("GovIthi", "Govīthi"),
]

doubled_word_re = re.compile(
    r"\b(the|and|from|pericarp)\s+\1\b",
    flags=re.IGNORECASE,
)

def clean_text(text: str) -> str:
    if not isinstance(text, str) or not text:
        return text
    for old, new in all_replacements:
        text = text.replace(old, new)
    text = doubled_word_re.sub(lambda m: m.group(0).split()[0], text)
    return text

for nama in data.get("namas", []):
    for field in ("gloss", "body", "additional_notes"):
        if field in nama:
            nama[field] = clean_text(nama[field])

dumped_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
updated_html = html[:json_start] + dumped_json + html[json_end:]

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(updated_html)

print("Done. Saved to", OUTPUT_FILE)
