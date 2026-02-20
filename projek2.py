'''
projek kedua masih mmenggunakan video tutorial yang sama. Kali ini saya membuat projek dua, ini merupakan projek generator madlib
yaitu user diminta untuk mengisi sebuah kata kunci yang berhubungan dengan ceritaa, nantinya kata yang sudah user isi akan mengganti kata di cerita 
. Kata yang wajib di isi dalam cerita mempunyai tanda <kata kunci>, nantinya program akan mengecek tanda <> dan meminta user untuk memasukan kata sesuai dengan yang diminta.


'''




with open('bahancerita.txt', 'r', encoding='utf-8') as f: 
    cerita = f.read() # membaca file dan menginisialisasi varialble 
    # print('baca cerita ini agar mengetahui apa yang akan dijawan!!\n')
    print(cerita)

isi_kata = set()
mulai_kata_pertama = -1

target1 = '<'
target2 = '>'


for i, char in enumerate(cerita): # loop yang akan mengecek string dalam file bahan cerita
    if char == target1: # jika bertemu dengan tanda < maka simpan ke posisi awal. 
        mulai_kata_pertama = i
    if char == target2 and mulai_kata_pertama != -1: #jika bertemu dengan tanda terakhir 
        kata = cerita[mulai_kata_pertama: i + 1] # maka ambil string dari kedua tanda 
        isi_kata.add(kata) # menyimpan nya ke dalam set
        mulai_kata_pertama = -1 # reset kembali 

jawaban_pengguna = {}

for kata in isi_kata:
    jawaban = input('Masukkan kata ' + kata + ': ')# meminta input user 

    jawaban_pengguna[kata] = jawaban # menyimpan ke dalam jawaban pengguna

for kata in isi_kata:
    cerita = cerita.replace(kata, jawaban_pengguna[kata]) # mengganti tanda <> di dalam cerita yang sudah diisi oleh user

print(cerita)

