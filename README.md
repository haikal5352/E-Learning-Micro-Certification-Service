# Implementasi Platform E-Learning Micro-Certification dengan Integrasi Google Gemini AI dan Arsitektur Microservice

![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey.svg)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38B2AC.svg)
![Google Gemini](https://img.shields.io/badge/AI-Google_Gemini_API-orange.svg)

## 📌 Deskripsi Project

**MicroCert** (E-Learning Micro-Certification Service) adalah platform pembelajaran online inovatif yang dirancang untuk menjembatani kesenjangan antara pendidikan tradisional dan kebutuhan industri melalui sistem **Micro-Credentials** (sertifikasi modular). Berbeda dengan Learning Management System (LMS) konvensional yang kaku, sistem ini dibangun dengan mengadaptasi gaya startup teknologi modern yang menonjolkan UI/UX futuristik, responsif, dan interaktif menggunakan teknik *Glassmorphism* dan *Gradient UI*.

Dari sisi arsitektur perangkat lunak, sistem ini mengimplementasikan konsep **Microservice Architecture** di mana fitur-fitur utama (seperti manajemen pengguna, manajemen kursus, pengujian, dan penerbitan sertifikat) dirancang sebagai layanan yang terdecoupling. Pendekatan ini memastikan skalabilitas, kemudahan pemeliharaan, dan performa tinggi meskipun diakses oleh banyak pengguna secara bersamaan.

Selain itu, nilai jual utama dari platform ini adalah penerapan **Generative AI Integration**. Dengan memanfaatkan kemampuan Natural Language Processing (NLP) tingkat lanjut, sistem ini mampu mengotomatisasi pembuatan evaluasi pembelajaran. Instruktur tidak perlu lagi menyusun pertanyaan kuis secara manual; sistem akan memproses materi bacaan dan secara instan menghasilkan kuis yang relevan, dinamis, dan terstruktur.

### ✨ Fitur Utama
1. **Desain Modern & Responsif**: Menggunakan Tailwind CSS untuk UI yang elegan, animasi smooth, dan antarmuka *glassmorphism* yang memukau.
2. **Simulasi Microservice**: Platform dibagi berdasarkan fungsionalitas (User, Course, Quiz, Certificate).
3. **AI-Powered Quiz Generator (Microservice API)**: 
   Sistem ini terintegrasi dengan **Google Gemini LLM API** (`google-generativeai`). Instruktur cukup mengunggah materi bacaan (teks), dan sistem secara otomatis akan berinteraksi dengan model AI untuk *meng-generate* kuis Pilihan Ganda secara cerdas dan real-time. Hasil kuis dikembalikan dalam format JSON yang kemudian di-render secara interaktif menggunakan JavaScript.

## 🛠️ Teknologi yang Digunakan
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript, Tailwind CSS (CDN)
- **AI Integration:** Google Gemini API (`gemini-1.5-flash`)
- **Environment Management:** `python-dotenv`

---

## 💻 Cara Menjalankan Project Secara Lokal

Ikuti langkah-langkah di bawah ini untuk menjalankan aplikasi di komputer Anda:

### 1. Clone Repository
```bash
git clone https://github.com/username-anda/E-Learning-Micro-Certification-Service.git
cd E-Learning-Micro-Certification-Service
```

### 2. Install Dependencies
Pastikan Anda sudah menginstall Python di komputer Anda. Sangat disarankan untuk menggunakan Virtual Environment.
```bash
pip install -r requirements.txt
```

### 3. Setup Google Gemini API Key
Agar fitur **AI Quiz Generator** dapat berfungsi, Anda membutuhkan API Key dari Google Gemini.
1. Dapatkan API Key gratis di [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Buat file bernama `.env` di root folder project (sejajar dengan `app.py`).
3. Masukkan kode berikut ke dalam file `.env`:
```env
GEMINI_API_KEY=masukkan_api_key_anda_disini
```

### 4. Jalankan Aplikasi
Jalankan server Flask dengan perintah berikut:
```bash
python app.py
```

### 5. Akses Melalui Browser
Buka browser favorit Anda dan kunjungi URL berikut:
👉 **http://127.0.0.1:5000**

---

## 🧭 Navigasi Halaman Utama
- `/` - Halaman Utama (Landing Page)
- `/courses` - Daftar Kursus
- `/features` - Detail Fitur (Termasuk penjelasan AI & Microservices)
- `/student/learning` - **Demo Integrasi AI** (Di sini Anda bisa menguji coba fitur *Generate AI Quiz*)

## 📝 Lisensi
Project ini dibuat untuk tujuan edukasi dan portofolio pengembangan sistem Microservice & AI.
