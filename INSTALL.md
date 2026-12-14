# Instalasi profil GitHub mramdhani

1. Ekstrak ZIP.
2. Buka https://github.com/mramdhani/mramdhani. Simpan salinan README lama bila diperlukan.
3. Ganti isi README.md dengan file README.md dalam paket ini.
4. Upload seluruh folder assets/ ke root repository melalui Add file > Upload files atau Git. Struktur root harus berisi README.md dan assets/*.svg. Jangan mengunggah folder profile-animated sebagai folder pembungkus.
5. Commit ke default branch. Buka https://github.com/mramdhani untuk memeriksa hasil.

Animasi header, keahlian, kartu proyek, dan footer memakai CSS di dalam SVG yang ditampilkan sebagai gambar. Tidak memerlukan JavaScript atau workflow. Pengunjung yang mengaktifkan reduced motion dapat melihat versi statis. Rendering pada GitHub perlu diperiksa setelah commit.

Jika snake sudah berfungsi, biarkan workflow lama. Jika belum, gunakan .github/workflows/snake.yml di paket ini, lalu jalankan Generate contribution animation melalui Actions > Run workflow.

Untuk Git CLI, setelah clone repository, salin README.md dan assets/ ke root repository, lalu:
git add README.md assets/
git commit -m "Redesign GitHub profile with animated SVG cards"
git push

File build_assets.py opsional. Jalankan python3 build_assets.py jika ingin mengubah teks atau desain SVG dan membuat ulang README; proses ini tidak membutuhkan paket Python eksternal.

Pengaturan sidebar opsional: Edit profile, isi nama Muhamad Ramdani, website https://muhramdani.com, bio Senior Frontend Engineer | Enterprise Web & Full-Stack Development, dan perbarui perusahaan sesuai status saat ini.
