# Tutorial Enkripsi plaintext ke biner dengan RC4 menggunakan python

jalankan program dengan python
```powershell
python enkripsi_RC4.py
```

masukan input plaintext
```powershell
Masukkan plaintext: aku
```

masukan input key
```powershell
Masukkan key: 123
```

maka akan muncul chipertext
```
Ciphertext dalam biner (8-bit group):
00110010 10011011 11001010
```

# Tutorial Dekripsi chipertext biner ke plaintext dengan RC4 menggunakan python

jalankan program dengan python
```powershell
python dekripsi_RC4.py
```

masukan input chipertext
```powershell
Masukkan ciphertext (biner 8-bit dipisah spasi): 00110010 10011011 11001010
```

masukan input key
```powershell
Masukkan key: 123
```

maka akan muncul plaintext
```
Plaintext hasil dekripsi:
aku
```