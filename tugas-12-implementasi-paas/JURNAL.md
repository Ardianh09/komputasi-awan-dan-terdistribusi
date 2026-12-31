
# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
* Nama platform: Render.
* Alasan: Saya memilih Render karena platform ini bisa digunakan untuk menjalankan aplikasi Python secara online. Selain itu, Render juga bisa dihubungkan langsung dengan GitHub sehingga proses deployment menjadi lebih mudah. Render juga menyediakan paket gratis yang bisa digunakan untuk mencoba deployment aplikasi.

## Kendala saat deploy
* Kendala yang ditemukan:
  1. Saat melakukan push ke GitHub, muncul error karena terdapat perubahan pada repository GitHub yang belum ada di laptop.
  2. Saat melakukan deployment di Render, saya mengalami kendala ketika diminta memasukkan informasi kartu pembayaran.
  3. Meskipun sudah memilih paket Free Tier dan menghubungkan akun GitHub, proses pembuatan Web Service masih meminta verifikasi kartu.

* Cara mengatasinya:
  1. Saya menjalankan perintah `git pull --rebase origin main` untuk menyamakan repository lokal dengan repository GitHub.
  2. Setelah itu, saya menjalankan `git push origin main` dan proses push berhasil.
  3. Saya mencoba kembali membuat Web Service di Render dengan memilih Python 3.
  4. Saya mengatur Root Directory sesuai folder tugas 12, kemudian mengisi Build Command dan Start Command.
  5. Saya juga mencoba memeriksa pengaturan Billing dan menghubungkan metode pembayaran, tetapi proses deployment masih belum bisa dilanjutkan.

## Link aplikasi aktif
* Repository GitHub: https://github.com/Ardianh09/komputasi-awan-dan-terdistribusi
* Link aplikasi Render: Belum tersedia karena proses deployment masih terkendala verifikasi kartu pembayaran.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 31-12-2026 | ChatGPT | Bagaimana cara melakukan deployment aplikasi Python Flask menggunakan Render? | Memberikan arahan mengenai cara menghubungkan GitHub dengan Render dan mengatur konfigurasi deployment. | Saya mengikuti panduan tersebut dan menyesuaikan pengaturannya dengan folder tugas yang dikerjakan. |
| 31-12-2026 | ChatGPT | Bagaimana cara mengatasi error saat melakukan git push ke GitHub? | Menyarankan penggunaan git pull --rebase origin main sebelum melakukan push kembali. | Saya mencoba perintah tersebut melalui terminal VS Code sampai proses push berhasil. |
| 31-12-2026 | ChatGPT | Kenapa Render masih meminta kartu pembayaran padahal sudah memilih paket gratis? | Memberikan penjelasan mengenai verifikasi pembayaran dan cara memeriksa pengaturan Billing. | Saya mencoba memeriksa Billing dan menghubungkan metode pembayaran di akun Render. |