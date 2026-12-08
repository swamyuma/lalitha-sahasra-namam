import argparse
import json
from pathlib import Path

# Targeted English/transliteration fixes in prose fields ("gloss", "body", "note", "meaning")
PROSE_REPLACEMENTS = {
    # Nama 1
    "Vāgdevīs": "Vāgdevī's",
    "Vyadikosa": "Viśvakośa",
    "Bhattarika": "Bhaṭṭārikā",
    "aisvarya": "aiśvarya",
    # Nama 2
    "lionthrone'": "lion-throne",
    "Shodasikala": "Ṣoḍaśīkalā",
    "Kāla (sixteenth)": "Kalā (sixteenth)",
    "Chaturlakshmi": "Caturlakṣmī",
    "Prakāva": "Prakāśa",
    "Sanketapaddhati": "Saṅketapaddhati",
    "Māyārājni ": "Māyārājñī",
    "Māyārājni": "Māyārājñī",
    # Nama 3
    "Bhāskarārāya": "Bhāskararāya",
    "Kamabindu": "Kāmabindu",
    "Madhyahindu": "Madhyabindu",
    "Simhasanesvari": "Siṃhāsaneśvarī",
    "himsa": "hiṃsā",
    "Pasyaka": "Paśyaka",
    "Kasyapa": "Kaśyapa",
    "Chaitanyabhairavi": "Caitanyabhairavī",
    "Sampatpradabhairavi": "Sampatpradābhairavī",
    # Nama 4
    "Sankshepasārīrakāchārya": "Saṅkṣepaśārīrakācārya",
    "0 Arjuna": "O Arjuna",
    "indescribable wheelform": "indescribable wheel-form",
    # Nama 5
    "samudyatā. ̄ ̄": "samudyatā)",
    "Mahishasura": "Mahiṣāsura",
    "Karma Pr.": "Kūrma Pr.",
    # Nama 6
    "Svachchandatantra": "Svacchandatantra",
    "Vāmakeśvaratantra": "Vāmakeśvaratantra",
    "Sūkshma": "Sūkṣma",
    "Mantra Śāstra": "Mantraśāstra",
    # Nama 9
    "elephanthook": "elephant-hook",
    "Parvachatussatisāstra": "Pūrvacatuṣṣaṭiśāstra",
    "Yogavasishta": "Yogavāsiṣṭha",
    "Paramatma": "Paramātman",
    "Vāmakesvara": "Vāmakeśvara",
    "Uttarachatussati": "Uttaracatuṣṣaṭi",
    # Nama 10
    "Gopavana grati": "Gopavana granthi",
    # Nama 11
    "Svacchandasaṃgraha": "Svacchandasaṃgraha",
    "confusing,'putting": "confusing, 'putting",
    "controlling'": "controlling'",
    "ing,' 'maddening": "exciting, 'maddening",
    "Ragasva": "Rāgasva",
    "Sthanu": "Sthāṇu",
    "Ankusa": "Aṅkuśa",
    "Anusvara": "Anusvāra",
    "Manorupa": "Manorūpa",
    "Kodaṇḍa Anusvāra": "Kodaṇḍa, Anusvāra",
    # Nama 32
    "a gems and gold": "a necklace of gems and gold",
    "chintākas": "cintakas",
    "Punyānandanatha": "Puṇyānandanātha",
    "Natananandanātha": "Naṭanānandanātha",
    # Nama 44
    "Brahimi": "Brahmā",
    "Simudrika": "Sāmudrika",
    "Parvathi": "Pārvatī",
    # Nama 48
    "sevadhih.)": "sevadhih).",
    # Nama 65
    "Sakties": "Śaktis",
    "Bhandāsura": "Bhaṇḍāsura",
    "Bhandimā": "Bhaṇḍimā",
    "Sūtra (Si.-Sa., I, 2)": "Sūtra (Śi.-Sū., I, 2)",
    "Pūrnāhambhāva": "Pūrṇāhambhāva",
    "Evasamvit": "Svasamvit",
    # Nama 67
    "Aśvārūdhādhishtitaśvak": "Aśvārūḍhādhiṣṭhitāśvakoṭikoṭibhirāvṛtā",
    "Asvārudha": "Aśvārūḍhā",
    "aridha": "ārūḍha",
    "Yogabhumika": "Yogabhūmikā",
    "Bhumika": "Bhūmikā",
    "Ichchāsaktih": "Icchāśaktiḥ",
    "Bhairavata": "Bhairavatā",
    "Drisyam Sariram": "Dṛśyam Śarīram",
    # Nama 68
    "Mantrinitha": "Mantriṇī",
    "Chakrarija": "Cakrarāja",
    "Saktopāya": "Śāktopāya",
    "Sambhavopāya": "Śāmbhavopāya",
    "Chakresatva": "Cakreśatva",
    "Sarvayudha": "Sarvāyudha",
    "Suddhavidyā": "Śuddhavidyā",
    # Nama 81
    "Mahipasupata": "Mahāpāśupata",
    "Mahāpasupata": "Mahāpāśupata",
    "parupatastra": "pāśupatastra",
    "Mahaparupata": "Mahāpāśupata",
    # Nama 82
    "Śanyaka": "Śūnyaka",
    "Śānyaka": "Śūnyaka",
    "Sayniya": "Sāyujya",
    "Prarabdha": "Prārabdha",
    "Jivabhāva": "Jīvabhāva",
    # Nama 84
    "Dev!": "Devī",
    "Ādisakti": "Ādiśakti",
    "Ādinatha": "Ādinātha",
    "malājnāna": "malājñāna",
    "jivana": "jīvana",
    "Partyabhijnāhridaya": "Pratyabhijñāhṛdaya",
    # Nama 98
    "radya": "Pādya",
    "Bhashana": "Bhūṣaṇa",
    "Ājnachakra": "Ājñācakra",
    "Nirajana": "Nīrājana",
    "Saragha": "Sahasrāra",
    "Maladhārakunda": "Mūlādhārakuṇḍa",
    # Nama 101
    "Manipuranta": "Maṇipūrānta",
    "Maladhāra": "Mūlādhāra",
    "Miladhāra": "Mūlādhāra",
    # Nama 104
    "anabata": "anāhata",
    "kāmarā ja": "kāmarāja",
    "hrillekhas": "hrīllekhās",
    "Rudragrandhis": "Rudragranthis",
    # Nama 111
    "Svadhisthana": "Svādhiṣṭhāna",
    "Arunopanishad": "Āruṇopaniṣad",
    "Priśnis": "Pṛśnis",
    "Pativratā": "Patīvratā",
    "Sukasamhita": "Śukasaṃhitā",
    # Nama 112
    "Sthanesvara": "Sthāneśvara",
    # Nama 113
    "Mīmāṃsākavādakautūhala": "Mīmāṃsāvādakautūhala",
    "Pravrittirupa": "Pravṛttirūpa",
    "Maheś'vari": "Māheśvarī",
    "Ājna": "Ājñā",
    "Sakalanishkala": "Sakalaniṣkala",
    # Nama 115
    "Bradra": "Bhadra",
    # Nama 116
    "Saughabyas": "Saubhāgyas",
    "Parijata (Taruraya)": "Pārijāta (Tarurāja)",
    "nishpa": "niṣpāva",
    # Nama 117
    "Chchalākshara": "Chhalākṣara",
    # Nama 118
    "gauna": "gauṇa",
    "Bhaktimimamsa": "Bhaktimīmāṃsā",
    # Nama 119
    "Brahmā Sūtra": "Brahma Sūtra",
    "Rajamārtānda": "Rājamārtaṇḍa",
    "Mimamsas": "Mīmāṃsās",
    "Nityatantra": "Nityātantra",
    # Nama 122
    "Sāktī": "Śāktī",
    "Mantri": "Mantrī",
    "Devī. Bhag. Pr.": "Devī Bhāg. Pr.",
    # Nama 123
    "Mark. Pr.": "Mārk. Pr.",
    "Raktadandika": "Raktadaṇḍikā",
    "āsrama": "āśrama",
    "Salina": "Śālīna",
    "Anekārthadhvanimanjari": "Anekārthadhvanimañjarī",
    # Nama 124
    "Śarvani": "Śarvāṇī",
    "Angāraka": "Aṅgāraka",
    # Nama 126
    "allpervading": "all-pervading",
    "Rudrāni": "Rudrāṇī",
}


def extract_const_data(html: str) -> tuple[int, int, dict]:
  marker = "const DATA"
  start_idx = html.find(marker)
  if start_idx == -1:
    raise ValueError("Could not locate `const DATA` in HTML.")

  eq_idx = html.find("=", start_idx)
  if eq_idx == -1:
    raise ValueError("Could not locate `=` after `const DATA`.")

  brace_start = html.find("{", eq_idx)
  if brace_start == -1:
    raise ValueError("Could not locate opening `{` for `DATA`.")

  depth = 0
  in_string = False
  escape = False

  for i in range(brace_start, len(html)):
    ch = html[i]
    if escape:
      escape = False
      continue
    if ch == "\\":
      if in_string:
        escape = True
      continue
    if ch == '"':
      in_string = not in_string
      continue
    if not in_string:
      if ch == "{":
        depth += 1
      elif ch == "}":
        depth -= 1
        if depth == 0:
          json_str = html[brace_start : i + 1]
          return brace_start, i + 1, json.loads(json_str)

  raise ValueError("Unterminated `{...}` block for `const DATA`.")


def fix_text(text: str, replacements: dict[str, str]) -> tuple[str, int]:
  count = 0
  for old, new in replacements.items():
    if old in text:
      occurrences = text.count(old)
      text = text.replace(old, new)
      count += occurrences
  return text, count


def fix_nama_entry(nama: dict) -> int:
  total_fixes = 0
  for field in ("gloss", "body", "additional_notes"):
    if isinstance(nama.get(field), str):
      nama[field], c = fix_text(nama[field], PROSE_REPLACEMENTS)
      total_fixes += c

  wbw = nama.get("wbw")
  if isinstance(wbw, dict):
    for field in ("meaning", "note"):
      if isinstance(wbw.get(field), str):
        wbw[field], c = fix_text(wbw[field], PROSE_REPLACEMENTS)
        total_fixes += c
    for word in wbw.get("words", []):
      if isinstance(word, dict) and isinstance(word.get("gloss"), str):
        word["gloss"], c = fix_text(word["gloss"], PROSE_REPLACEMENTS)
        total_fixes += c

  return total_fixes


def main() -> None:
  parser = argparse.ArgumentParser(
      description="Fix English typos in index.html DATA."
  )
  parser.add_argument(
      "input_file",
      nargs="?",
      default="index.html",
      help="Path to index.html",
  )
  parser.add_argument(
      "-o", "--output", default="index_fixed.html", help="Output file path"
  )
  parser.add_argument(
      "--in-place", action="store_true", help="Overwrite input file directly"
  )
  args = parser.parse_args()

  in_path = Path(args.input_file)
  out_path = in_path if args.in_place else Path(args.output)

  html = in_path.read_text(encoding="utf-8")
  brace_start, brace_end, data = extract_const_data(html)

  fixes = sum(fix_nama_entry(entry) for entry in data.get("namas", []))
  updated_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
  updated_html = html[:brace_start] + updated_json + html[brace_end:]

  out_path.write_text(updated_html, encoding="utf-8")
  print(f"Applied {fixes} replacement(s). Saved to: {out_path}")


if __name__ == "__main__":
  main()
