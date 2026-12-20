# ==========================================
# PROGRAM ALGORITMA DIJKSTRA
# VERSI PROGRAMIZ
# ==========================================

# DATA GRAF
DATA = {
    "A": {"B": 7, "C": 15, "D": 5},
    "B": {"A": 7, "E": 6},
    "C": {"A": 15},
    "D": {"A": 5, "E": 8},
    "E": {"B": 6, "D": 8, "F": 1, "G": 12},
    "F": {"E": 1, "G": 15},
    "G": {"E": 12, "F": 15}
}


# ==========================================
# FUNGSI DIJKSTRA
# ==========================================

def dijkstra(graf, mulai):

    jarak = {}

    sebelumnya = {}

    belum_dikunjungi = list(graf.keys())

    for node in graf:
        jarak[node] = float("inf")

    jarak[mulai] = 0

    while belum_dikunjungi:

        sekarang = min(
            belum_dikunjungi,
            key=lambda node: jarak[node]
        )

        if jarak[sekarang] == float("inf"):
            break

        belum_dikunjungi.remove(sekarang)

        for tetangga in graf[sekarang]:

            bobot = graf[sekarang][tetangga]

            alternatif = jarak[sekarang] + bobot

            if alternatif < jarak[tetangga]:

                jarak[tetangga] = alternatif

                sebelumnya[tetangga] = sekarang

    return jarak, sebelumnya


# ==========================================
# FUNGSI MENCARI RUTE
# ==========================================

def rute(sebelumnya, tujuan):

    hasil = [tujuan]

    while tujuan in sebelumnya:

        tujuan = sebelumnya[tujuan]

        hasil.append(tujuan)

    hasil.reverse()

    return hasil


# ==========================================
# PENGUJIAN MANUAL
# ==========================================

def pengujian():

    print("\n===================================")
    print("       PENGUJIAN OTOMATIS")
    print("===================================")

    graf = DATA

    jarak, sebelumnya = dijkstra(graf, "A")

    # Pengujian 1
    if jarak["A"] == 0:
        print("TEST 1: Jarak A = 0 [BERHASIL]")
    else:
        print("TEST 1: [GAGAL]")

    # Pengujian 2
    if jarak["B"] == 7:
        print("TEST 2: Jarak B = 7 [BERHASIL]")
    else:
        print("TEST 2: [GAGAL]")

    # Pengujian 3
    if jarak["E"] == 13:
        print("TEST 3: Jarak E = 13 [BERHASIL]")
    else:
        print("TEST 3: [GAGAL]")

    # Pengujian 4
    if jarak["G"] == 25:
        print("TEST 4: Jarak G = 25 [BERHASIL]")
    else:
        print("TEST 4: [GAGAL]")

    # Pengujian 5
    jalur = rute(sebelumnya, "G")

    if jalur == ["A", "B", "E", "G"]:
        print("TEST 5: Rute terpendek [BERHASIL]")
    else:
        print("TEST 5: [GAGAL]")

    print("===================================")


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

print("===================================")
print("      PROGRAM ALGORITMA DIJKSTRA")
print("===================================")

graf = DATA

jarak, sebelumnya = dijkstra(graf, "A")

print("\nJarak terpendek dari titik A:")

for tujuan in graf:

    print("A ke", tujuan, "=", jarak[tujuan])


print("\nRute terpendek dari A ke G:")

jalur = rute(sebelumnya, "G")

print(" -> ".join(jalur))

print("\nTotal jarak:", jarak["G"])

pengujian()

print("\nPROGRAM SELESAI")

# ==========================================
# PROGRAM ALGORITMA DIJKSTRA
# VERSI PROGRAMIZ
# ==========================================

# DATA GRAF
DATA = {
    "A": {"B": 7, "C": 15, "D": 5},
    "B": {"A": 7, "E": 6},
    "C": {"A": 15},
    "D": {"A": 5, "E": 8},
    "E": {"B": 6, "D": 8, "F": 1, "G": 12},
    "F": {"E": 1, "G": 15},
    "G": {"E": 12, "F": 15}
}


# ==========================================
# FUNGSI DIJKSTRA
# ==========================================

def dijkstra(graf, mulai):

    jarak = {}

    sebelumnya = {}

    belum_dikunjungi = list(graf.keys())

    for node in graf:
        jarak[node] = float("inf")

    jarak[mulai] = 0

    while belum_dikunjungi:

        sekarang = min(
            belum_dikunjungi,
            key=lambda node: jarak[node]
        )

        if jarak[sekarang] == float("inf"):
            break

        belum_dikunjungi.remove(sekarang)

        for tetangga in graf[sekarang]:

            bobot = graf[sekarang][tetangga]

            alternatif = jarak[sekarang] + bobot

            if alternatif < jarak[tetangga]:

                jarak[tetangga] = alternatif

                sebelumnya[tetangga] = sekarang

    return jarak, sebelumnya


# ==========================================
# FUNGSI MENCARI RUTE
# ==========================================

def rute(sebelumnya, tujuan):

    hasil = [tujuan]

    while tujuan in sebelumnya:

        tujuan = sebelumnya[tujuan]

        hasil.append(tujuan)

    hasil.reverse()

    return hasil


# ==========================================
# PENGUJIAN MANUAL
# ==========================================
