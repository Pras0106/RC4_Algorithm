def rc4(plaintext, key):
    # Konversi plaintext dan key ke dalam bentuk bytes (UTF-8)
    plaintext_bytes = plaintext.encode('utf-8')
    key_bytes = key.encode('utf-8')

    # =====================
    # KSA (Key Scheduling)
    # =====================
    # Inisialisasi array S dengan nilai 0–255
    S = list(range(256))
    j = 0
    # Panjang key dalam bytes
    key_length = len(key_bytes)

    # Proses pencampuran awal S berdasarkan key
    for i in range(256):
        # Hitung indeks j baru
        j = (j + S[i] + key_bytes[i % key_length]) % 256
        # Tukar nilai S[i] dengan S[j]
        S[i], S[j] = S[j], S[i]

    # Salin state S untuk digunakan pada tahap PRGA
    S_state = S.copy()

    # =====================
    # PRGA (Pseudo-Random Generation Algorithm)
    # =====================
    i = 0
    j = 0
    # Menyimpan keystream yang dihasilkan
    keystream = []

    # Generate keystream sepanjang plaintext
    for _ in range(len(plaintext_bytes)):
        # Increment i secara modular 256
        i = (i + 1) % 256
        # Update j berdasarkan nilai S_state[i]
        j = (j + S_state[i]) % 256
        # Tukar S_state[i] dan S_state[j]
        S_state[i], S_state[j] = S_state[j], S_state[i]
        # Ambil nilai K dari hasil kombinasi S_state[i] dan S_state[j]
        K = S_state[(S_state[i] + S_state[j]) % 256]
        # Tambahkan K ke dalam keystream
        keystream.append(K)

    # =====================
    # XOR (Proses Enkripsi)
    # =====================
    ciphertext = []
    # XOR setiap byte plaintext dengan byte keystream
    for p, k in zip(plaintext_bytes, keystream):
        ciphertext.append(p ^ k)

    # Kembalikan hasil ciphertext dalam bentuk list integer
    return ciphertext


def to_binary_8bit(data):
    # Ubah setiap byte menjadi representasi biner 8-bit lalu gabungkan dengan spasi
    return ' '.join(format(byte, '08b') for byte in data)


# ================= MAIN =================
# Input plaintext dari pengguna
plaintext = input("Masukkan plaintext: ")
# Input key dari pengguna
key = input("Masukkan key: ")

# Proses enkripsi RC4
cipher = rc4(plaintext, key)

# Tampilkan hasil ciphertext dalam format biner 8-bit
print("\nCiphertext dalam biner (8-bit group):")
print(to_binary_8bit(cipher))