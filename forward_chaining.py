"""
Forward-chaining expert system in pure Python.

Coursework example — Sistem Pakar (Expert Systems) class,
Universitas Battuta.

The knowledge base contains IF-THEN rules. Inference starts from known
facts and repeatedly fires any rule whose conditions are all satisfied,
adding new facts until no rule can fire anymore (data-driven reasoning).

Example domain: simple plant-problem diagnosis.
"""

# Knowledge base: (conditions, conclusion)
RULES = [
    ({"daun_menguning", "tanah_kering"}, "kekurangan_air"),
    ({"daun_menguning", "tanah_basah_terus"}, "akar_busuk"),
    ({"bercak_coklat_daun", "daun_rontok"}, "infeksi_jamur"),
    ({"kekurangan_air"}, "siram_lebih_rutin"),
    ({"akar_busuk"}, "kurangi_penyiraman_dan_ganti_media"),
    ({"infeksi_jamur"}, "semprot_fungisida"),
    ({"siram_lebih_rutin", "daun_menguning"}, "pantau_kelembapan_tanah"),
]

# Human-readable labels for facts/conclusions
LABELS = {
    "daun_menguning": "daun menguning",
    "tanah_kering": "tanah kering",
    "tanah_basah_terus": "tanah selalu basah",
    "bercak_coklat_daun": "bercak coklat pada daun",
    "daun_rontok": "daun rontok",
    "kekurangan_air": "tanaman kekurangan air",
    "akar_busuk": "akar busuk",
    "infeksi_jamur": "infeksi jamur",
    "siram_lebih_rutin": "siram lebih rutin",
    "kurangi_penyiraman_dan_ganti_media": "kurangi penyiraman & ganti media tanam",
    "semprot_fungisida": "semprot fungisida",
    "pantau_kelembapan_tanah": "pantau kelembapan tanah tiap hari",
}


def forward_chain(initial_facts, rules=RULES, verbose=True):
    """Run forward chaining until no new facts can be derived."""
    facts = set(initial_facts)
    step = 1
    changed = True
    while changed:
        changed = False
        for conditions, conclusion in rules:
            if conditions <= facts and conclusion not in facts:
                facts.add(conclusion)
                changed = True
                if verbose:
                    cond = " DAN ".join(LABELS.get(c, c) for c in sorted(conditions))
                    print(f"Langkah {step}: JIKA {cond} "
                          f"MAKA {LABELS.get(conclusion, conclusion)}")
                    step += 1
    return facts


if __name__ == "__main__":
    # Observed symptoms (facts given by the user)
    gejala = {"daun_menguning", "tanah_kering"}
    print("Fakta awal:", ", ".join(LABELS[g] for g in sorted(gejala)))
    print("\nProses penalaran (forward chaining):")
    hasil = forward_chain(gejala)
    baru = hasil - gejala
    print("\nKesimpulan yang ditarik sistem:")
    for f in sorted(baru):
        print(f"  - {LABELS.get(f, f)}")
