def ksa(key_bytes):
    # Inisialisasi array S dengan nilai 0–255
    S = list(range(256))
    j = 0
    # Panjang key dalam bytes
    key_length = len(key_bytes)

    # Proses pencampuran awal berdasarkan key (sama seperti enkripsi)
    for i in range(256):
        # Hitung indeks j baru
        j = (j + S[i] + key_bytes[i % key_length]) % 256
        # Tukar nilai S[i] dan S[j]
        S[i], S[j] = S[j], S[i]

    # Kembalikan state S hasil KSA
    return S


def prga(S, data_length):
    i = 0
    j = 0
    # Menyimpan keystream yang dihasilkan
    keystream = []

    # Generate keystream sepanjang data yang akan didekripsi
    for _ in range(data_length):
        # Increment i secara modular 256
        i = (i + 1) % 256
        # Update j berdasarkan nilai S[i]
        j = (j + S[i]) % 256
        # Tukar S[i] dan S[j]
        S[i], S[j] = S[j], S[i]
        # Ambil nilai K dari kombinasi S[i] dan S[j]
        K = S[(S[i] + S[j]) % 256]
        # Tambahkan K ke dalam keystream
        keystream.append(K)

    # Kembalikan keystream
    return keystream


def rc4_decrypt(cipher_bytes, key):
    # Konversi key ke dalam bytes UTF-8
    key_bytes = key.encode('utf-8')

    # Jalankan KSA untuk mendapatkan state awal S
    S = ksa(list(key_bytes))

    # Jalankan PRGA untuk menghasilkan keystream
    keystream = prga(S, len(cipher_bytes))

    # XOR ciphertext dengan keystream untuk mendapatkan plaintext
    plaintext_bytes = []
    for c, k in zip(cipher_bytes, keystream):
        plaintext_bytes.append(c ^ k)

    # Kembalikan plaintext dalam bentuk string UTF-8
    return bytes(plaintext_bytes).decode('utf-8')


def binary_to_bytes(binary_input):
    # Pisahkan input biner berdasarkan spasi
    binary_list = binary_input.strip().split()
    # Konversi setiap biner 8-bit menjadi integer
    return [int(b, 2) for b in binary_list]


# ================= MAIN =================

# Input ciphertext dalam format biner 8-bit
cipher_binary = input("Masukkan ciphertext (biner 8-bit dipisah spasi): ")
# Input key untuk dekripsi
key = input("Masukkan key: ")

# Konversi ciphertext biner menjadi list integer
cipher_bytes = binary_to_bytes(cipher_binary)

# Proses dekripsi RC4
plaintext = rc4_decrypt(cipher_bytes, key)

# Tampilkan hasil plaintext
print("\nPlaintext hasil dekripsi:")
print(plaintext)