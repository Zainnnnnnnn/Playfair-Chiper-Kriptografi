import string

class PlayfairCipher:
    def __init__(self, key):
        # Buat matriks kunci 5x5 dari key yang diberikan
        self.key = self.__generate_key_matrix(key)

    def __generate_key_matrix(self, key):
        """
        Generate key matrix 5x5 berdasarkan kata kunci.
        - Hilangkan huruf J (digabung dengan I)
        - Hapus huruf duplikat 
        - Tambahkan sisa huruf alfabet
        """
        key = key.upper().replace("J", "I")
        key = "".join([c for c in key if c in string.ascii_uppercase])

        result = []
        for char in key:
            if char not in result:
                result.append(char)

        for char in string.ascii_uppercase:
            if char == "J":  # biasanya J dianggap sama dengan I
                continue
            if char not in result:
                result.append(char)

        matrix = [result[i:i+5] for i in range(0, 25, 5)]
        return matrix

    def __find_position(self, char):
        """
        Cari koordinat (row, col) dari suatu huruf di key matrix.
        Kalau huruf J, otomatis diganti I.
        """
        if char == "J":
            char = "I"
        for row_idx, row in enumerate(self.key):
            if char in row:
                return row_idx, row.index(char)
        return None

    def __process_text(self, text, encrypt=True):
        """
        Proses enkripsi atau dekripsi Playfair Cipher.
        - Pisah teks jadi pasangan huruf (digraph)
        - Terapkan aturan:
          * Sama baris: geser kanan (encrypt), geser kiri (decrypt)
          * Sama kolom: geser bawah (encrypt), geser atas (decrypt)
          * Rectangle: tukar baris kolom yang sama 
        """
        text = text.upper().replace("J", "I")
        text = "".join([c for c in text if c in string.ascii_uppercase])

        pairs = []
        i = 0
        while i < len(text):
            a = text[i]
            b = ''
            if i+1 < len(text):
                b = text[i+1]
            if a == b:  # kalau ada huruf berulang → sisipkan X
                pairs.append(a + 'X')
                i += 1
            else:
                if b:
                    pairs.append(a + b)
                    i += 2
                else:  # kalau jumlah huruf ganjil, tambahkan X di akhir
                    pairs.append(a + 'X')
                    i += 1

        result = ""
        for a, b in pairs:
            row_a, col_a = self.__find_position(a)
            row_b, col_b = self.__find_position(b)

            if row_a == row_b:  # sama baris
                if encrypt:
                    result += self.key[row_a][(col_a+1) % 5]
                    result += self.key[row_b][(col_b+1) % 5]
                else:
                    result += self.key[row_a][(col_a-1) % 5]
                    result += self.key[row_b][(col_b-1) % 5]

            elif col_a == col_b:  # sama kolom
                if encrypt:
                    result += self.key[(row_a+1) % 5][col_a]
                    result += self.key[(row_b+1) % 5][col_b]
                else:
                    result += self.key[(row_a-1) % 5][col_a]
                    result += self.key[(row_b-1) % 5][col_b]

            else:  # rectangle (beda baris, beda kolom)
                result += self.key[row_a][col_b]
                result += self.key[row_b][col_a]

        return result

    def encrypt(self, plaintext):
        """Fungsi enkripsi Playfair Cipher"""
        return self.__process_text(plaintext, encrypt=True)

    def decrypt(self, ciphertext):
        """Fungsi dekripsi Playfair Cipher"""
        return self.__process_text(ciphertext, encrypt=False)


# -------------------------------
# MAIN PROGRAM INTERAKTIF
# -------------------------------
print("=== Playfair Cipher ===")
print("Pilih mode:\n1. Enkripsi\n2. Dekripsi")
mode = input("Masukkan pilihan (1/2): ").strip()

key = input("Masukkan key: ").strip()
cipher = PlayfairCipher(key)

if mode == "1":
    plaintext = input("Masukkan plaintext: ").strip()
    encrypted = cipher.encrypt(plaintext)
    print("\n--- HASIL ENKRIPSI ---")
    print("Key       :", key)
    print("Plaintext :", plaintext)
    print("Ciphertext:", encrypted)

elif mode == "2":
    ciphertext = input("Masukkan ciphertext: ").strip()
    decrypted = cipher.decrypt(ciphertext)
    print("\n--- HASIL DEKRIPSI ---")
    print("Key        :", key)
    print("Ciphertext :", ciphertext)
    print("Plaintext  :", decrypted)

else:
    print("Pilihan tidak valid!")
