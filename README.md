# Docker-Web-Counter
Aplikasi web sederhana dengan fitur penghitung kunjungan menggunakan Flask, Redis, dan Nginx yang dijalankan dengan Docker Compose.

## Latar Belakang

Pada tugas ini, saya membuat sebuah aplikasi web sederhana yang telah di-dockerisasi menggunakan Docker dan Docker Compose.
Tujuan dari pembuatan aplikasi ini adalah untuk memahami konsep containerization serta integrasi beberapa service dalam satu environment.

## Teknologi yang Digunakan
1. Flask (Python) sebagai backend aplikasi
2. Redis sebagai penyimpanan data counter
3. Nginx sebagai reverse proxy
4. Docker & Docker Compose untuk containerization

## Arsitektur Sistem
Aplikasi ini terdiri dari 3 container:

1. Flask App → menangani request dan menampilkan counter
2. Redis → menyimpan jumlah kunjungan
3. Nginx → sebagai perantara antara client dan aplikasi

## Cara Menjalankan Aplikasi

Berikut langkah-langkah untuk menjalankan aplikasi yang telah saya buat:

1. Pastikan Docker sudah terinstall dan dalam kondisi berjalan.

2. Clone repository project:
   git clone https://github.com/Silva-TI/Docker-Web-Counter.git
   cd Docker-Web-Counter

4. Jalankan seluruh service menggunakan Docker Compose:
   docker compose up -d

5. Tunggu hingga semua container (Flask, Redis, dan Nginx) berhasil berjalan.

6. Buka browser dan akses aplikasi melalui:
   http://localhost

7. Lakukan refresh pada halaman untuk melihat jumlah kunjungan yang terus bertambah.


## Cara Menghentikan Aplikasi

Untuk menghentikan seluruh container, jalankan perintah berikut:
docker compose down

## Catatan

Jika terdapat perubahan pada kode atau terjadi error saat menjalankan aplikasi, dapat menggunakan perintah berikut:
docker compose up --build

## Author
Nama: Silva Nurzanatul Dahmalena 
NIM: 0110224021
