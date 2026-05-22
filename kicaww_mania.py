#!/usr/bin/env python3

# Ini adalah daftar "kotak peralatan" yang dipinjam program untuk bisa bekerja
import os
import sys
import time
import cv2
from PIL import Image
import numpy as np
import platform

# Ini adalah fungsi untuk membuat gerakan video jadi lebih halus
def interpolate_frames(frame1, frame2, factor):
    # Jika salah satu gambar tidak ada, gunakan gambar yang tersedia saja
    if frame1 is None or frame2 is None:
        return frame1 if frame1 is not None else frame2

    # Mencampur dua gambar supaya perpindahannya tidak patah-patah
    return cv2.addWeighted(frame1, 1 - factor, frame2, factor, 0)

# Ini fungsi untuk mengubah gambar asli menjadi huruf-huruf (ASCII art)
def frame_to_ascii(frame, width=80):
    # Mengubah gambar berwarna menjadi hitam putih
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Menghitung ukuran gambar agar pas di layar
    height, width_orig = gray.shape
    aspect_ratio = height / width_orig
    new_height = int(aspect_ratio * width * 0.43)

    # Mengubah ukuran gambar agar tidak terlalu besar
    resized = cv2.resize(gray, (width, new_height))

    # Mengubah data gambar agar bisa diolah menjadi huruf
    img = Image.fromarray(resized)

    # Ini adalah daftar huruf/simbol dari yang paling "terang" sampai "gelap"
    chars = " .:-=+*#%@"

    # Mengubah tiap titik warna (pixel) menjadi huruf
    pixels = list(img.getdata())
    char_length = len(chars)
    ascii_str = ''.join([chars[min(pixel // 25, char_length - 1)] for pixel in pixels])

    # Menyusun huruf-huruf tersebut menjadi baris demi baris
    ascii_img = '\n'.join([ascii_str[i:i+width] for i in range(0, len(ascii_str), width)])

    return ascii_img

# Ini fungsi utama untuk menjalankan videonya
def play_video(video_path, max_duration=20, ascii_width=80, interpolation_factor=2):
    # Membuka file videonya
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"[!] Error: Tidak bisa membuka video {video_path}")
        return

    # Mengambil info kecepatan video asli
    original_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = frame_count / original_fps

    # Menghitung kecepatan supaya gerakan videonya mulus
    fps = original_fps * interpolation_factor
    frame_delay = 1 / fps
    max_frames = int(fps * max_duration) if max_duration else frame_count

    # Menampilkan info awal di layar
    print(f"[+] Pemutar Video ASCII")
    print(f"[+] File: {video_path}")
    print(f"[+] Kecepatan: {fps:.2f}")
    print(f"[+] Durasi: {min(duration, max_duration):.2f} detik")
    print(f"[+] Tekan Ctrl+C untuk berhenti")
    time.sleep(2)

    try:
        frame_index = 0
        start_time = time.time()

        # Membaca gambar pertama
        ret, prev_frame = cap.read()
        if not ret:
            print("[!] Error: Tidak bisa membaca gambar pertama")
            return

        current_frame = None
        original_frame_index = 0

        # Melakukan perulangan untuk menampilkan setiap gambar video
        while frame_index < max_frames:
            if frame_index % interpolation_factor == 0:
                prev_frame = current_frame if current_frame is not None else prev_frame
                ret, current_frame = cap.read()
                if not ret:
                    break
                original_frame_index += 1
            else:
                interp_factor = (frame_index % interpolation_factor) / interpolation_factor
                frame = interpolate_frames(prev_frame, current_frame, interp_factor)

            # Menghitung waktu agar videonya tidak terlalu cepat atau lambat
            target_time = start_time + (frame_index / fps)
            current_time = time.time()

            if current_time < target_time + frame_delay:
                frame_index += 1
                continue

            # Membersihkan layar
            sys.stdout.write("\033[H\033[J")

            display_frame = current_frame if frame_index % interpolation_factor == 0 else frame

            # Mengubah gambar jadi tulisan
            ascii_frame = frame_to_ascii(display_frame, width=ascii_width)

            # Menulis info di layar
            sys.stdout.write(f"Frame: {frame_index+1}/{min(frame_count, max_frames)} | ")
            sys.stdout.write(f"Waktu: {(frame_index/fps):.2f}s\n")

            # Menampilkan hasil
            sys.stdout.write(ascii_frame)
            sys.stdout.flush()

            # Delay biar nyaman dilihat
            current_time = time.time()
            sleep_time = max(0, target_time - current_time)
            if sleep_time > 0:
                time.sleep(sleep_time)

            frame_index += 1

        # Jika video sudah selesai
        elapsed_time = time.time() - start_time
        fps_achieved = frame_index / elapsed_time if elapsed_time > 0 else 0

        sys.stdout.write("\033[H\033[J")
        print(f"[+] Video selesai")
        print(f"[+] Total gambar ditampilkan: {frame_index}")
        print(f"[+] Kecepatan nyata: {fps_achieved:.2f}")

    except KeyboardInterrupt:
        print("\n[!] Berhenti")

    finally:
        cap.release()

# Bagian untuk memulai program
if __name__ == "__main__":
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
    else:
        video_path = "C:\Users\Hype AMD\Desktop\pyton\Vidio\kicaww.mp4"

    # Memastikan file videonya benar-benar ada
    if not os.path.exists(video_path):
        print(f"[!] Error: File '{video_path}' tidak ketemu")
        print(f"[!] Cara pakai: python {sys.argv[0]} [C:\Users\Hype AMD\Desktop\pyton\Vidio\kicaww.mp4]")
        sys.exit(1)

    # Pengaturan khusus jika menggunakan Windows
    if platform.system() == 'Windows':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)

    # Memulai pemutar video
    play_video(video_path, interpolation_factor=3)