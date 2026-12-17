"""Your Pillow Texts You at Midnight — make.fun $2/3, cap 140, ends with period.

Recall (tipe 3 benda bicara, §45 Bank 50,6% / §47 Bed 45,4%):
satu mekanisme fisik tunggal (flip cari sisi dingin -> warm dent),
benda jadi saksi/sekutu berdaya tawar, jam+angka kausal, sting terakhir.
Dilarang: list tiga hal, laporan lucu tanpa leverage, penutup ringkasan.

Adu varian satu mekanisme (flip/warm dent), pairwise lawan brief:
1. "12:04 a.m. You've flipped me to the cool side 6 times tonight; the warm
   dent you keep returning to has memorized your 3 a.m. crying face."
   -> saksi kuat, tapi "crying face" menutup datar.
2. "It's midnight. That warm dent is shaped exactly like your head at
   3 a.m., and I have kept every word you whispered into it."
   -> hangat, kurang twist; flip hilang.
3. "12:00 a.m. Flip me once more and I tell the mattress what you whispered
   into my warm side at 3:14."
   -> leverage ancaman rahasia, sting jam; tapi bantal jadi musuh, bukan sekutu.
4. "Midnight. You flipped me 9 times hunting the cool side; both sides are
   warm now, and so is the secret you cried into me at 3 a.m."
   -> eskalasi angka bagus, "so is the secret" agak dipaksakan.
5. "12:07 a.m. I held your head through 4 alarms, 2 breakdowns and one
   3 a.m. text you deleted. The cool side is gone. It's just us now."
   -> list disease tiga hal, DITOLAK §47.
6. "It's midnight and you've flipped me 7 times. There is no cool side
   left, only the warm dent that knows why you cried at 3 a.m."
   -> bersih, satu mekanisme, saksi; kandidat kuat.
7. "12:00 a.m. Flip me again and I'll still keep your 3 a.m. secret; the
   warm dent you made is the only witness, and I'm not talking."
   -> sekutu eksplisit, tapi dua beat menjelaskan hal sama.
8. "Midnight. The dent your head made at 11 is still warm, and I already
   know you'll be back at 3 to cry into it."
   -> ramalan lucu, flip/angka kausal lemah.

Pemenang adu: varian 6 dipadatkan — jam literal midnight di depan,
7 flip kausal menghapus cool side (konsekuensi terlihat), warm dent jadi
saksi yang tahu alasan tangis 3 a.m. (daya tawar tanpa ancaman), kata
terakhir "3 a.m." sting waktu. Satu kalimat, budget berfungsi.
"""

ENTRY = (
    "Midnight. You've flipped me 7 times hunting the cool side; "
    "there isn't one left, just the warm dent that knows why you cried at 3 a.m."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".")
    assert ENTRY.endswith("3 a.m."), ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY), ENTRY)
