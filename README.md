# Latihan SKD CPNS (Android)

Aplikasi latihan SKD offline: 990 soal TWK, TIU, dan TKP dengan pembahasan, simulasi 110 soal / 100 menit, serta ringkasan materi dan alur SSCASN.

## Mengunduh APK

1. Buka tab **Releases** di halaman repo ini (kolom kanan).
2. Pilih rilis terbaru, lalu unduh **LatihanSKD.apk**.
3. Buka file tersebut di HP Android. Jika muncul peringatan, izinkan "Instal dari sumber tidak dikenal" untuk browser/file manager yang dipakai.

APK dibuat otomatis oleh GitHub Actions setiap ada perubahan di branch `main`
(lihat tab **Actions**). Untuk membuat ulang secara manual: Actions → Build APK → Run workflow.

## Isi proyek

- `app/src/main/assets/` – halaman aplikasi (`index.html`), bank soal (`data.json`), gambar soal TIU (`im/`).
- `app/src/main/java/.../MainActivity.java` – WebView yang membuka halaman dari assets (tanpa internet).

Progres latihan tersimpan di HP masing-masing. Menghapus data aplikasi atau uninstall akan menghapus progres.
