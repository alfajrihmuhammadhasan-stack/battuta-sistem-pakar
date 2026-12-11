# Battuta — Sistem Pakar (Expert Systems)

Coursework from the **Sistem Pakar** class, Information Systems program,
Universitas Battuta.

## What's inside

- `forward_chaining.py` — a small forward-chaining inference engine in pure
  Python, with a plant-problem diagnosis knowledge base as the example.

## How forward chaining works

Forward chaining is **data-driven** reasoning:

1. Start from known facts (observed symptoms).
2. Find every IF–THEN rule whose conditions are all satisfied.
3. Fire those rules and add their conclusions as new facts.
4. Repeat until no rule can fire anymore.

Example run — facts: *yellowing leaves* + *dry soil*:

```
Langkah 1: JIKA daun menguning DAN tanah kering MAKA tanaman kekurangan air
Langkah 2: JIKA tanaman kekurangan air MAKA siram lebih rutin
Langkah 3: JIKA daun menguning DAN siram lebih rutin MAKA pantau kelembapan tanah tiap hari
```

Run it:

```bash
python3 forward_chaining.py
```

---

## Penjelasan (Bahasa Indonesia)

Repo ini berisi tugas mata kuliah **Sistem Pakar** Universitas Battuta.
Program `forward_chaining.py` adalah mesin inferensi sederhana: mulai dari
fakta awal (gejala yang diamati), sistem mencocokkan aturan IF–THEN di basis
pengetahuan, menarik kesimpulan baru, dan mengulang prosesnya sampai tidak
ada aturan yang bisa dijalankan lagi. Contoh domainnya adalah diagnosis
masalah tanaman.
