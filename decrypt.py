from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

# Nilai RSA (public key N, e) dan private exponent d (jika kamu memiliki)
N = 145906768007583323230186939349070635292401872375357164399581871019873438799005  # modulus
e = 65537  # public exponent
d = 123456789  # private exponent, ganti dengan nilai yang benar jika kamu memilikinya

# Construct RSA key (modulus N, public exponent e, private exponent d)
private_key = RSA.construct((N, e, d))

# Inisialisasi dekripsi menggunakan private key
cipher = PKCS1_v1_5.new(private_key)

# Membaca data terenkripsi
with open('announcement_encrypted.md', 'r') as encrypted_file:
    encrypted_data = encrypted_file.readlines()

# Dekripsi setiap baris
decrypted_data = ""
for line in encrypted_data:
    encrypted_value = int(line.strip())  # Konversi dari string ke integer
    decrypted_char = chr(cipher.decrypt(encrypted_value.to_bytes((encrypted_value.bit_length() + 7) // 8, 'big'), None))  # Dekripsi
    decrypted_data += decrypted_char

# Simpan hasil dekripsi ke file
with open('announcement_decrypted.md', 'w') as decrypted_file:
    decrypted_file.write(decrypted_data)

print("Dekripsi selesai, file disimpan sebagai 'announcement_decrypted.md'")
